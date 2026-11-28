#!/usr/bin/env python3
"""Read-only source migration. Never executes SQL or overwrites edited Markdown."""
import argparse, collections, datetime as dt, hashlib, html, json, re, shutil, unicodedata
from pathlib import Path
from urllib.parse import unquote, urlparse
from bs4 import BeautifulSoup
from markdownify import markdownify
import yaml

PROJECT = Path(__file__).resolve().parents[1]
TABLES = {'node','node_revisions','term_data','term_node','files','url_alias','image','wysiwyg_imageupload_entity','content_type_video','upload'}

def sql_values(text):
    """MySQL literal reader: escaped quotes, commas, newlines, NULL, extended INSERT."""
    i = 0
    while i < len(text):
        if text[i] != '(':
            i += 1; continue
        i += 1; row = []
        while True:
            while text[i].isspace(): i += 1
            if text[i] == "'":
                i += 1; value = []
                while i < len(text):
                    c = text[i]; i += 1
                    if c == '\\':
                        c = text[i]; i += 1
                        value.append({'n':'\n','r':'\r','t':'\t','0':'\0','Z':'\x1a'}.get(c,c))
                    elif c == "'":
                        if i < len(text) and text[i] == "'": value.append("'"); i += 1
                        else: break
                    else: value.append(c)
                row.append(''.join(value))
            else:
                start = i
                while text[i] not in ',)': i += 1
                token = text[start:i].strip()
                row.append(None if token.upper() == 'NULL' else int(token) if re.fullmatch(r'-?\d+', token) else token)
            while text[i].isspace(): i += 1
            sep = text[i]; i += 1
            if sep == ')': break
            if sep != ',': raise ValueError('Malformed SQL value')
        yield row

def read_sql(path):
    text = path.read_text(encoding='utf-8', errors='replace')
    tables = {}
    qualifier = r'(?:`[^`]+`\.)?'
    for table in TABLES:
        schema = re.search(r'CREATE TABLE\s+' + qualifier + '`'+table+r'`\s*\((.*?)\)\s*(?:ENGINE|TYPE)', text, re.S|re.I)
        if not schema: tables[table] = []; continue
        columns = re.findall(r'^\s*`([^`]+)`', schema[1], re.M)
        rows = []
        pattern = r'^INSERT INTO\s+'+qualifier+'`'+table+r'`\s*(\([^\n]*?\))?\s*VALUES\s*(.*?);\s*(?=\n|$)'
        for insert in re.finditer(pattern,text,re.M|re.S|re.I):
            cols = re.findall(r'`([^`]+)`',insert[1]) if insert[1] else columns
            for values in sql_values(insert[2]):
                if len(cols) != len(values): raise ValueError(f'{table}: column count mismatch')
                rows.append(dict(zip(cols, values)))
        tables[table] = rows
    return tables

def slugify(value):
    value = unicodedata.normalize('NFKD',value).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',value).strip('-') or 'untitled'

def date(value):
    if isinstance(value,(int,float)): return dt.datetime.fromtimestamp(value,dt.timezone.utc).date().isoformat()
    return str(value or '')[:10]

def plain(value): return BeautifulSoup(value or '', 'html.parser').get_text(' ',strip=True)
def key(value): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',value).lower())

def migrate(args):
    out = args.output.resolve(); content = out/'src/content/works'; content.mkdir(parents=True,exist_ok=True)
    static = out/'static'; static.mkdir(exist_ok=True)
    report = {'counts':{},'missing_media':[], 'unsupported_embeds':[], 'conflicts':[], 'skipped_unpublished':[], 'vimeo_status':'not supplied', 'pending_video_media':[]}
    matches_path = out/'vimeo-matches.json'
    vimeo_matches = json.loads(matches_path.read_text()) if matches_path.exists() else {}
    video_map_path = out/'video-map.json'
    video_map = json.loads(video_map_path.read_text()) if video_map_path.exists() else {}
    works = []; used = set(); aliases = {}; media_seen = set()
    def add(meta, body, preferred):
        slug = preferred
        if slug in used: slug = f'{slug}-{meta.get("legacy_nid", meta.get("vimeo_id", len(works)))}'
        used.add(slug); meta['slug'] = slug
        works.append({'meta':meta,'html':body})
        return works[-1]
    # Copy public export assets only, never databases, server code or configuration.
    for directory in ('assets','media'):
        source = args.publii/directory
        if source.exists(): shutil.copytree(source,static/directory,dirs_exist_ok=True)
    for path in sorted(args.publii.glob('*/index.html')):
        if path.parent.name in {'tag','authors','page'}: continue
        soup = BeautifulSoup(path.read_text(),'html.parser')
        entry = soup.select_one('.post__entry'); heading = soup.select_one('h1')
        if not entry or not heading: continue
        schema = next((json.loads(x.string) for x in soup.select('script[type="application/ld+json"]') if x.string and 'datePublished' in x.string),{})
        image = soup.select_one('.hero__image img')
        title = heading.get_text(' ',strip=True)
        meta = {'title':title,'date':date(schema.get('datePublished')),'updated':date(schema.get('dateModified')),'source':'publii','tags':[x.get_text(' ',strip=True) for x in soup.select('.post__tag a')], 'summary':plain(str(entry))[:240]}
        if image: meta['featured_image'] = (image.get('data-src') or image.get('src','')).replace('https://billh.art','')
        if image and image.parent.select_one('figcaption'): meta['image_caption']=image.parent.select_one('figcaption').get_text(' ',strip=True)
        add(meta,str(entry),path.parent.name)
    report['counts']['publii'] = len(works)
    tables = read_sql(args.sql)
    report['counts']['sql_tables'] = {k:len(v) for k,v in tables.items()}
    revisions = {r['vid']:r for r in tables['node_revisions']}
    terms = {r['tid']:r['name'] for r in tables['term_data']}
    tags = collections.defaultdict(list)
    for r in tables['term_node']: tags[r['nid']].append(terms.get(r['tid'],str(r['tid'])))
    file_rows = {r['fid']:r for r in tables['files']}
    inline_images = {r['iid']:r for r in tables['wysiwyg_imageupload_entity']}
    images = collections.defaultdict(list)
    for r in tables['image']:
        if r['fid'] in file_rows: images[r['nid']].append((r['image_size'],file_rows[r['fid']]['filepath']))
    video_records = {r['nid']:r for r in tables['content_type_video']}
    attachments = collections.defaultdict(list)
    for r in tables['upload']:
        if r.get('list') and r['fid'] in file_rows: attachments[r['vid']].append((r,file_rows[r['fid']]))
    legacy = {r['src']:r['dst'] for r in tables['url_alias']}
    for n in tables['node']:
        if not n['status']: report['skipped_unpublished'].append(n['nid']); continue
        rev = revisions.get(n.get('vid'),n)
        meta = {'title':n['title'] or f'Untitled (archive entry {n["nid"]})','date':date(n['created']),'updated':date(n['changed']),'source':'drupal','legacy_nid':n['nid'],'tags':sorted(set(tags[n['nid']])),'summary':re.sub(r'\[\[?[^\]]+\]\]?', '', plain(rev.get('teaser') or rev.get('body','')))[:240]}
        body = rev.get('body','')
        video = video_records.get(n['nid'])
        if video and video.get('field_video_fid') in file_rows:
            meta['archive_video'] = file_rows[video['field_video_fid']]['filepath']
            thumbnail = re.search(r'files/[^"]+\.jpg',video.get('field_video_data') or '')
            if thumbnail: meta['featured_image'] = thumbnail[0]
        for attachment, file in attachments[n.get('vid')]:
            if not file['filemime'].startswith(('image/','video/')):
                body += '<p><a href="'+html.escape(file['filepath'],quote=True)+'">'+html.escape(attachment['description'] or file['filename'])+'</a></p>'
        if images[n['nid']]:
            candidates = sorted(images[n['nid']],key=lambda x: x[0] not in ('_original','original'))
            meta['featured_image'] = candidates[0][1]
        match = next((w for w in works if w['meta']['source'] == 'publii' and key(w['meta']['title']) == key(n['title'])),None)
        if match:
            match['meta'].update(source='merged',legacy_nid=n['nid'])
            if meta.get('archive_video'): match['meta']['archive_video'] = meta['archive_video']
            match['meta']['tags'] = sorted(set(match['meta']['tags']+meta['tags']))
            # Preserve the older text as an explicitly dated section, avoiding silent loss.
            if plain(body) and plain(body) != plain(match['html']): match['html'] += '\n<h2>From the archive ('+meta['date']+')</h2>\n'+body
            work = match
        else: work = add(meta,body,slugify(meta['title']))
        aliases['node/'+str(n['nid'])] = work['meta']['slug']
        if 'node/'+str(n['nid']) in legacy: aliases[legacy['node/'+str(n['nid'])]] = work['meta']['slug']
    # Vimeo IDs already present in both sources are authoritative matches.
    for w in works:
        ids = re.findall(r'(?:player\.)?vimeo\.com/(?:video/)?(\d+)',w['html'])
        if ids: w['meta']['vimeo_id'] = ids[0]
    if args.vimeo and args.vimeo.exists():
        data = json.loads(args.vimeo.read_text()); entries = data.get('entries',[data])
        report['vimeo_status'] = 'imported'; report['counts']['vimeo_enriched'] = sum(bool(v and v.get('metadata_status') == 'oembed') for v in entries); report['counts']['vimeo_entries'] = len(entries)
        for v in entries:
            if not v or not str(v.get('id','')).isdigit(): continue
            vid = str(v['id']); title = v.get('title') or 'Vimeo '+vid
            matches = [w for w in works if w['meta'].get('vimeo_id') == vid or key(w['meta']['title']) == key(title) or w['meta']['slug'] in vimeo_matches.get(vid,[])]
            if matches:
                for w in matches:
                    w['meta'].update(vimeo_id=vid,source='merged')
                    w['meta']['tags']=sorted(set(w['meta']['tags']+(v.get('tags') or [])))
            else:
                upload = v.get('upload_date') or ''
                add({'title':title,'date':f'{upload[:4]}-{upload[4:6]}-{upload[6:8]}' if len(upload)==8 else '', 'source':'vimeo','vimeo_id':vid,'tags':v.get('tags') or [],'summary':(v.get('description') or '')[:240]},html.escape(v.get('description') or ''),slugify(title))
    used_tags = {tag for w in works for tag in w['meta']['tags']}
    for tid, tag in terms.items():
        if tag in used_tags: aliases['taxonomy/term/'+str(tid)] = 'tags/'+slugify(tag)
    for old_path, tag in {'phd/stories':'stories about you','phd/mv':'memetic variations','phd/experimental':'experimental','phd/methods':'methods','phd/writing':'writing'}.items():
        if tag in used_tags: aliases[old_path] = 'tags/'+slugify(tag)
    def media_url(value):
        value = unquote(value)
        if value.startswith(('https://billh.art/','http://billh.art/')): return '/'+value.split('/',3)[3]
        parsed = urlparse(value); path = parsed.path
        if 'files/' not in path: return value
        if parsed.hostname and parsed.hostname not in {'billhart.id.au','www.billhart.id.au','toolshed.artschool.utas.edu.au','toolshed.arthbt.utas.edu.au','localhost','127.0.0.1'}: return value
        rel = path.split('files/',1)[1]
        if rel in {'sitemap/sitemap.html','sitemap/navigator.html','sitemap/vidmap.html'}: return '/explore/'
        if '..' in Path(rel).parts: return value
        for root in args.media:
            source = root/rel
            if source.is_file() and source.resolve().is_relative_to(root.resolve()):
                target = static/'media/archive'/rel
                target.parent.mkdir(parents=True,exist_ok=True)
                if str(source) not in media_seen:
                    # The restored print viewers occupy the original Flash URLs.
                    restored = (
                        target.suffix == '.html'
                        and target.is_file()
                        and 'data-zoomify=' in target.read_text(errors='replace')
                    )
                    if not restored:
                        shutil.copy2(source,target)
                    media_seen.add(str(source))
                return '/media/archive/'+rel
        report['missing_media'].append(value)
        return value
    def rewrite_link(value):
        parsed = urlparse(value)
        if not parsed.hostname or parsed.hostname in {'billhart.id.au','www.billhart.id.au','toolshed.artschool.utas.edu.au','toolshed.arthbt.utas.edu.au','billh.art'}:
            path = parsed.path.strip('/').removeprefix('billhart/')
            clean = re.sub(r'(?:^|/)(?:default\.htm|index\.html)$','',path)
            clean = clean.lstrip('./')
            candidates = [k for k in aliases if k == clean or k.endswith('/'+clean)] if clean else []
            if clean in aliases: target = aliases[clean]
            elif len(candidates) == 1: target = aliases[candidates[0]]
            else: target = None
            if target: return '/'+target+'/'+('#'+parsed.fragment if parsed.fragment else '')
        return media_url(value)
    manifest_path = out/'migration-manifest.json'
    old = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    manifest = dict(old)
    redirects_path = out/'src/lib/server/work-redirects.json'
    retired_works = json.loads(redirects_path.read_text()) if redirects_path.exists() else {}
    for w in works:
        meta = w['meta']
        if meta['slug'] in retired_works:
            continue
        soup = BeautifulSoup(w['html'],'html.parser')
        for elem in soup.select('script, style, object, embed'):
            if elem.name in ('object','embed'): report['unsupported_embeds'].append(meta['slug'])
            elem.decompose()
        embed_ids = []
        for frame in soup.select('iframe'):
            url = frame.get('src') or frame.get('data-src','')
            match = re.search(r'vimeo.com/(?:video/)?(\d+)',url)
            if match:
                embed_ids.append(match[1]); frame.decompose()
            else:
                a = soup.new_tag('a',href=url); a.string='View embedded media'; frame.replace_with(a)
        # Resolve Drupal image-assist references to original image records.
        raw = str(soup)
        def assist(m):
            nid = int(m[1]); candidates = images.get(nid,[])
            if not candidates: report['missing_media'].append('image-assist:'+str(nid)); return ''
            file = sorted(candidates,key=lambda x:x[0] not in ('_original','original'))[0][1]
            return '<img src="'+html.escape(file,quote=True)+'" alt="" />'
        raw = re.sub(r'\[img_assist\|nid=(\d+)[^\]]*\]',assist,raw)
        def inline_image(m):
            record = inline_images.get(int(m[1]),{})
            file = file_rows.get(record.get('fid'),{})
            if not file: report['missing_media'].append(meta['slug']+':wysiwyg:'+m[1]); return '<p>[Archive image unavailable]</p>'
            return '<img src="'+html.escape(file['filepath'],quote=True)+'" alt="'+html.escape(record.get('title',''),quote=True)+'" />'
        raw = re.sub(r'\[\[wysiwyg_imageupload:(\d+):[^\]]*\]\]',inline_image,raw)
        soup = BeautifulSoup(raw,'html.parser')
        for elem in soup.find_all(True):
            if elem.get('data-src'): elem['src'] = elem['data-src']
            for attr in ('href','src','poster'):
                if elem.get(attr): elem[attr] = rewrite_link(elem[attr])
        anchors = []
        for elem in soup.find_all(True):
            anchor = elem.get('id') or (elem.get('name') if elem.name == 'a' else None)
            if anchor and anchor not in anchors:
                token = 'LEGACYANCHOR'+str(len(anchors))+'END'
                anchors.append(anchor)
                elem.insert_before(soup.new_string(token))
        body = markdownify(str(soup),heading_style='ATX',bullets='-').strip()
        # Literal braces must not become executable Svelte expressions.
        body = body.replace('{','&amp;#123;').replace('}','&amp;#125;')
        body = re.sub(r'<(?=[\s0-9=])', '&lt;', body)
        for i, anchor in enumerate(anchors):
            body = body.replace('LEGACYANCHOR'+str(i)+'END','\n\n<span id="'+html.escape(anchor,quote=True)+'"></span>\n\n')
        if embed_ids: body = '\n\n'.join('<VimeoEmbed id="'+vid+'" />' for vid in dict.fromkeys(embed_ids))+'\n\n'+body
        if meta.get('vimeo_id') and '<VimeoEmbed' not in body: body += '\n\n<VimeoEmbed id="'+meta['vimeo_id']+'" />'
        if '<VimeoEmbed' in body: body = '<script>\n  import VimeoEmbed from "#lib/components/VimeoEmbed.svelte";\n</script>\n\n'+body
        if meta.get('featured_image'): meta['featured_image']=media_url(meta['featured_image'])
        if meta['slug'] in video_map: meta['video_file'] = video_map[meta['slug']]
        if meta.get('archive_video') and not meta.get('vimeo_id') and not meta.get('video_file'):
            report['pending_video_media'].append({'slug':meta['slug'],'title':meta['title'],'path':meta['archive_video']})
        text = '---\n'+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False)+'---\n\n'+body+'\n'
        target = content/(meta['slug']+'.md'); digest = hashlib.sha256(text.encode()).hexdigest()
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() not in {old.get(target.name),digest}:
            report['conflicts'].append(target.name); continue
        target.write_text(text); manifest[target.name] = digest
    (out/'src/lib/server').mkdir(parents=True,exist_ok=True)
    (out/'src/lib/server/legacy-aliases.json').write_text(json.dumps(aliases,indent=2))
    # Only remove stale, unchanged machine-generated entries; preserve user edits.
    current_files = {w['meta']['slug']+'.md' for w in works if w['meta']['slug'] not in retired_works}
    for name, digest in old.items():
        target = content/name
        if name not in current_files and target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
            target.unlink(); manifest.pop(name,None)
    manifest_path.write_text(json.dumps(manifest,indent=2))
    report['counts']['works'] = len(current_files); report['counts']['media_copied'] = len(media_seen)
    report['missing_media'] = sorted(set(report['missing_media']))
    report['unsupported_embeds'] = sorted(set(report['unsupported_embeds']))
    (out/'migration-report.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--publii',type=Path,default=PROJECT.parent/'publii-billh.art/output')
    p.add_argument('--sql',type=Path,default=next((PROJECT.parent/'old drupal website/billhart.id.au-files').glob('*.sql'),Path('drupal-backup.sql')))
    p.add_argument('--media',type=Path,action='append')
    p.add_argument('--vimeo',type=Path,default=PROJECT/'sources/vimeo.json')
    p.add_argument('--output',type=Path,default=PROJECT)
    args=p.parse_args()
    if not args.media: args.media=[PROJECT.parent/'old drupal website/billhart.id.au-files/billhart/files',PROJECT.parent/'old drupal website/billhart.id.au/files']
    migrate(args)
