<script module>
  let viewerLibrary;

  function loadViewer() {
    viewerLibrary ??= new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = '/assets/print-viewer/openseadragon.min.js';
      script.onload = () => resolve(window.OpenSeadragon);
      script.onerror = () => {
        script.remove();
        viewerLibrary = undefined;
        reject(new Error('Could not load OpenSeadragon'));
      };
      document.head.append(script);
    });
    return viewerLibrary;
  }
</script>

<script>
  import { onDestroy, tick } from 'svelte';

  let { works } = $props();
  let dialog = $state();
  let viewport = $state();
  let activeWork = $state(null);
  let viewerStatus = $state('loading');
  let viewer;
  let pendingOpen;

  const canZoom = $derived(activeWork && Math.max(activeWork.width, activeWork.height) >= 1600);

  async function open(event, work) {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;

    event.preventDefault();
    destroyViewer();
    const request = {};
    pendingOpen = request;
    activeWork = work;
    viewerStatus = 'loading';
    await tick();
    if (pendingOpen !== request) return;
    dialog.showModal();

    if (!canZoom) return;

    try {
      const OpenSeadragon = await loadViewer();
      if (pendingOpen !== request || !dialog.open) return;

      viewer = OpenSeadragon({
        element: viewport,
        showNavigationControl: false,
        showNavigator: false,
        visibilityRatio: 1,
        constrainDuringPan: true,
        maxZoomPixelRatio: 1,
        immediateRender: true,
        drawer: 'canvas'
      });
      viewer.addOnceHandler('tile-drawn', () => viewerStatus = 'ready');
      viewer.addHandler('open-failed', () => viewerStatus = 'failed');
      viewer.open({ type: 'image', url: work.image });
    } catch {
      if (pendingOpen === request) viewerStatus = 'failed';
    }
  }

  function zoom(factor) {
    viewer.viewport.zoomBy(factor).applyConstraints();
  }

  function destroyViewer() {
    pendingOpen = undefined;
    viewer?.destroy();
    viewer = undefined;
  }

  function reset() {
    if (dialog?.open) return;
    destroyViewer();
    activeWork = null;
  }

  onDestroy(destroyViewer);
</script>

<div class="gallery">
  {#each works as work (work.image)}
    <figure>
      <a href={work.image} onclick={(event) => open(event, work)} aria-label={`View ${work.title} larger`}>
        <img
          src={work.thumbnail}
          alt={work.title}
          width={work.thumbnailWidth}
          height={work.thumbnailHeight}
          loading="lazy"
        />
      </a>
      <figcaption>
        <h2>{work.title}</h2>
        <p>{work.comment}</p>
      </figcaption>
    </figure>
  {/each}
</div>

<dialog bind:this={dialog} onclose={reset} aria-label={activeWork?.title ?? 'Artwork'}>
  {#if activeWork}
    <div class="viewer">
      <header>
        <h2>{activeWork.title}</h2>
        <div class="viewer-controls">
          {#if canZoom}
            <button type="button" disabled={viewerStatus !== 'ready'} onclick={() => zoom(1.5)}>Zoom in</button>
            <button type="button" disabled={viewerStatus !== 'ready'} onclick={() => zoom(1 / 1.5)}>Zoom out</button>
            <button type="button" disabled={viewerStatus !== 'ready'} onclick={() => viewer.viewport.goHome()}>Fit image</button>
          {/if}
          <button type="button" onclick={() => dialog.close()}>Close</button>
        </div>
        {#if canZoom}
          <p class="viewer-instructions">Drag to pan. Scroll or pinch to zoom.</p>
        {/if}
      </header>
      {#if canZoom}
        <div class="viewport" bind:this={viewport} role="region" aria-label={`Zoomable artwork, ${activeWork.title}`}>
          {#if viewerStatus !== 'ready'}
            <div class="viewer-status" role="status">
              {#if viewerStatus === 'failed'}
                <a href={activeWork.image}>Open full-size image</a>
              {:else}
                Loading the drawing…
              {/if}
            </div>
          {/if}
        </div>
      {:else}
        <div class="viewport">
          <img src={activeWork.image} alt={activeWork.title} width={activeWork.width} height={activeWork.height} />
        </div>
      {/if}
    </div>
  {/if}
</dialog>

<style>
  .gallery {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 13rem), 1fr));
    gap: 1.75rem 1rem;
    margin-top: 1.5rem;
  }

  figure {
    min-width: 0;
    margin: 0;
  }

  figure a {
    display: block;
    border-radius: .5rem;
    overflow: hidden;
    cursor: zoom-in;
  }

  figure img {
    display: block;
    width: 100%;
    aspect-ratio: 3 / 4;
    object-fit: contain;
    background: #e5e2db;
  }

  figcaption h2 {
    margin: .6rem 0 .25rem;
    font-size: 1.75rem;
    line-height: 1.1;
  }

  figcaption p {
    margin: 0;
    white-space: pre-line;
  }

  dialog {
    width: min(95vw, 90rem);
    max-width: none;
    max-height: none;
    padding: 0;
    border: 0;
    border-radius: .75rem;
    background: #e8e6e1;
    color: #202020;
  }

  dialog::backdrop {
    background: rgb(0 0 0 / 80%);
  }

  .viewer {
    display: grid;
    grid-template-rows: auto minmax(0, 1fr);
    height: 92dvh;
  }

  .viewer header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: .5rem 1rem;
    padding: .6rem 1rem;
  }

  .viewer h2 {
    margin: 0;
    font-size: 1.75rem;
  }

  .viewer-controls {
    display: flex;
    flex-wrap: wrap;
    gap: .45rem;
  }

  .viewer button {
    padding: .45rem .75rem;
    border: 1px solid #696764;
    border-radius: .4rem;
    background: #f8f7f3;
    color: inherit;
    font: inherit;
  }

  .viewer button:enabled {
    cursor: pointer;
  }

  .viewer-instructions {
    flex-basis: 100%;
    margin: 0;
    font-size: .875rem;
  }

  .viewport {
    position: relative;
    overflow: hidden;
    background: #2d2c2a;
  }

  .viewer-status {
    position: absolute;
    inset: 0;
    z-index: 1;
    display: grid;
    place-items: center;
    color: #fff;
  }

  .viewer-status a {
    padding: .6rem .8rem;
    border-radius: .4rem;
    background: #f8f7f3;
  }

  .viewport :global(.openseadragon-canvas:focus-visible) {
    outline: 3px solid #b97650;
    outline-offset: -3px;
  }

  .viewport img {
    display: block;
    width: 100%;
    height: 100%;
    min-height: 0;
    object-fit: contain;
  }

</style>
