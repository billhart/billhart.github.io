#!/usr/bin/env python3
"""Restore the linked Flash print viewers from the original Drupal tile archive."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from PIL import Image

PROJECT = Path(__file__).resolve().parents[1]
MEDIA = PROJECT.parent / 'old drupal website/billhart.id.au-files/billhart/files'
VIEWERS = {
    'old/prints/IthinkTherefore.html': ("I think therefore I'm not sure if I am…", 'i-think-therefore-i-m-not-sure-if-i-am'),
    'old/prints/chatterbox.html': ('Chatterbox', 'chatterbox'),
    'old/prints/felt.html': ('Felt Before Thought', 'felt-before-thought'),
    'old/prints/stickyfingers.html': ('Sticky Fingers', 'sticky-fingers'),
    'prints/gloss/eyes-single.html': ('Contemplation', 'contemplation'),
    'prints/gloss/horse2-single.html': ('Tulpa', 'tulpa'),
    'prints/gloss/lips.html': ('The Interlocutor', 'the-interlocutor'),
    'prints/gloss/morgan-2.html': ('Gloss', 'gloss-193'),
    'prints/gloss/typewriter2.html': ('The Engines of Conception', 'the-engines-of-conception'),
}


def tile_paths(width, height, tile_size):
    """Zoomify sorts tiers smallest first and starts a new group every 256 tiles."""
    tiers = [(width, height)]
    while max(tiers[-1]) > tile_size:
        width, height = tiers[-1]
        tiers.append((width // 2, height // 2))
    index = 0
    for level, (width, height) in enumerate(reversed(tiers)):
        for y in range((height + tile_size - 1) // tile_size):
            for x in range((width + tile_size - 1) // tile_size):
                yield Path(f'TileGroup{index // 256}/{level}-{x}-{y}.jpg')
                index += 1


def viewer_html(title, slug, options):
    title = escape(title)
    config = escape(json.dumps(options, separators=(',', ':')), quote=True)
    thumbnail = escape(options['tilesUrl'] + 'TileGroup0/0-0-0.avif', quote=True)
    return f'''<!doctype html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — Bill Hart</title>
  <link rel="stylesheet" href="/assets/print-viewer/viewer.css">
  <script src="/assets/print-viewer/openseadragon.min.js" defer></script>
  <script src="/assets/print-viewer/viewer.js" defer></script>
</head>
<body>
  <main class="print-viewer">
    <header>
      <h1>{title}</h1>
      <a href="/{slug}/">Back to the work</a>
      <fieldset aria-label="Image controls" disabled>
        <button id="zoom-in" type="button">Zoom in</button>
        <button id="zoom-out" type="button">Zoom out</button>
        <button id="zoom-reset" type="button">Fit image</button>
      </fieldset>
    </header>
    <p id="image-instructions">Drag to pan. Scroll or pinch to zoom.</p>
    <p id="viewer-status" role="status">Loading the print…</p>
    <div id="print-image" role="region" aria-label="Zoomable print: {title}" aria-describedby="image-instructions" data-zoomify="{config}"></div>
    <noscript><p>Enable JavaScript to zoom and pan.</p><img src="{thumbnail}" alt="{title}"></noscript>
  </main>
</body>
</html>
'''


def restore(source_media, static, quality):
    archive = static / 'media/archive'
    total = 0
    with ThreadPoolExecutor(max_workers=8) as workers:
        for relative, (title, slug) in VIEWERS.items():
            source_page = source_media / relative
            match = re.search(r'zoomifyImagePath=([^&\s"<>]+)', source_page.read_text(), re.IGNORECASE)
            if not match:
                raise ValueError(f'No Zoomify tile path in {source_page}')
            tile_dir = Path(match[1].rstrip('/'))
            if tile_dir.parent != Path('.') or tile_dir.name == '..':
                raise ValueError(f'Unexpected tile directory in {source_page}')
            source = source_page.parent / tile_dir
            props = ET.parse(source / 'ImageProperties.xml').getroot().attrib
            width, height, tile_size = (int(props[name]) for name in ('WIDTH', 'HEIGHT', 'TILESIZE'))
            tiles = list(tile_paths(width, height, tile_size))
            actual = {f.relative_to(source) for f in source.glob('TileGroup*/*.jpg')}
            if len(tiles) != int(props['NUMTILES']) or set(tiles) != actual:
                raise ValueError(f'Tile coordinates disagree with the archived metadata for {title}')
            page = archive / relative
            target = page.parent / tile_dir
            for group in {tile.parent for tile in tiles}:
                (target / group).mkdir(parents=True, exist_ok=True)

            def encode(tile):
                output = (target / tile).with_suffix('.avif')
                temp = output.with_suffix('.avif.tmp')
                with Image.open(source / tile) as image:
                    image.save(temp, format='AVIF', quality=quality, speed=8, max_threads=1)
                temp.replace(output)
                return output.stat().st_size

            size = sum(workers.map(encode, tiles))
            options = dict(width=width, height=height, tileSize=tile_size,
                           tilesUrl='./' + tile_dir.as_posix() + '/', fileFormat='avif')
            page.write_text(viewer_html(title, slug, options), encoding='utf-8')
            total += size
            print(f'{title} ({width} × {height}): {len(tiles)} tiles, {size / 1e6:.1f} MB', flush=True)
    print(f'{total / 1e6:.1f} MB total')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--media', type=Path, default=MEDIA)
    parser.add_argument('--static', type=Path, default=PROJECT / 'static')
    parser.add_argument('--quality', type=int, choices=range(1, 101), default=48, metavar='1–100')
    args = parser.parse_args()
    restore(args.media, args.static, args.quality)


if __name__ == '__main__':
    main()
