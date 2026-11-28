<script>
  import { untrack } from 'svelte';
  import { forceSimulation, forceLink, forceManyBody, forceCenter, forceCollide } from 'd3-force';

  let { graph, selected, previews } = $props();

  let nodes = $state.raw([]);
  let links = $state.raw([]);
  let hovered = $state(null);
  let focused = $state(null);
  let dismissed = $state(null);
  let paused = $state(false);
  let svg;
  let simulation;
  let publish;
  let activeDrag = null;
  let dragged = false;

  const activeId = $derived(hovered ?? focused);
  const previewNode = $derived(activeId && activeId !== dismissed ? nodes.find(node => node.id === activeId) : null);
  const previewImages = $derived(previewNode ? previews.get(previewNode.id) ?? [] : []);
  const related = $derived(new Set(activeId ? [activeId, ...graph.links
    .filter(link => link.source === activeId || link.target === activeId)
    .flatMap(link => [link.source, link.target])] : []));
  const radius = node => 6 + Math.sqrt(node.count) * 3;
  const collectionSize = node => {
    const count = node.totalCount ?? node.count;
    return count + (count === 1 ? ' work' : ' works');
  };

  $effect(() => {
    activeDrag = null;
    if (!graph.nodes.length) {
      nodes = [];
      links = [];
      return;
    }

    const previousNodes = new Map(simulation?.nodes().map(node => [node.id, node]));
    const nextNodes = graph.nodes.map(node => {
      const previous = previousNodes.get(node.id);
      return { ...node, x: previous?.x, y: previous?.y };
    });
    const nextLinks = graph.links.map(link => ({ ...link }));

    if (!simulation) paused = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    // d3 mutates plain objects. Publish snapshots so Svelte sees each change.
    publish = () => {
      for (const node of nextNodes) {
        node.x = Math.max(60, Math.min(940, node.x));
        node.y = Math.max(40, Math.min(560, node.y));
      }
      nodes = nextNodes.map(node => ({ ...node }));
      links = nextLinks.map(link => ({ ...link, source: { ...link.source }, target: { ...link.target } }));
    };

    const nextSimulation = forceSimulation(nextNodes)
      .force('link', forceLink(nextLinks).id(node => node.id)
        .distance(link => 130 / Math.sqrt(link.weight)).strength(.12))
      .force('charge', forceManyBody().strength(-230))
      .force('center', forceCenter(500, 300))
      .force('collide', forceCollide(node => radius(node) + 18))
      .on('tick', publish);
    simulation = nextSimulation;

    if (untrack(() => paused)) nextSimulation.stop().tick(250);
    publish();

    return () => nextSimulation.stop();
  });

  function startDrag(event, id) {
    if (!event.isPrimary || event.button !== 0) return;
    const node = simulation.nodes().find(node => node.id === id);
    dragged = false;
    focused = null;
    activeDrag = { node, id: event.pointerId, x: event.clientX, y: event.clientY };
    event.currentTarget.setPointerCapture(event.pointerId);
  }

  function moveDrag(event) {
    if (activeDrag?.id !== event.pointerId) return;
    const { node, x, y } = activeDrag;
    if (!dragged) {
      if (Math.hypot(event.clientX - x, event.clientY - y) <= 3) return;
      dragged = true;
      dismissed = node.id;
      if (!paused) simulation.alphaTarget(.2).restart();
    }

    const point = svg.createSVGPoint();
    point.x = event.clientX;
    point.y = event.clientY;
    const local = point.matrixTransform(svg.getScreenCTM().inverse());
    node.fx = local.x;
    node.fy = local.y;
    if (paused) {
      simulation.tick();
      publish();
    }
  }

  function endDrag(event) {
    if (activeDrag?.id !== event.pointerId) return;
    activeDrag.node.fx = null;
    activeDrag.node.fy = null;
    activeDrag = null;
    simulation.alphaTarget(0);
  }

  function cancelDragClick(event) {
    if (dragged && event.detail !== 0) event.preventDefault();
    dragged = false;
  }

  function focusNode(event, id) {
    if (event.currentTarget.matches(':focus-visible')) {
      focused = id;
      dismissed = null;
    }
  }

  function toggleMotion() {
    paused = !paused;
    if (paused) simulation?.stop();
    else simulation?.alpha(.3).restart();
  }
</script>

<svelte:window onkeydown={event => {
  if (event.key === 'Escape' && previewNode) dismissed = activeId;
}} />

<div class="graph-toolbar">
  <p>Hover over or focus a node for a preview. Click or press Enter to open it. Drag to rearrange.</p>
  <button type="button" onclick={toggleMotion}>{paused ? 'Resume motion' : 'Pause motion'}</button>
</div>
<div class="graph-canvas">
  <svg bind:this={svg} viewBox="0 0 1000 600" class="tag-graph" role="group" aria-label="Interactive tag connections">
    <title>Connected themes in Bill Hart’s archive</title>
    {#each links as link (link.source.id + '|' + link.target.id)}
      <line x1={link.source.x} y1={link.source.y} x2={link.target.x} y2={link.target.y}
        stroke="currentColor" stroke-width={Math.min(5, Math.sqrt(link.weight))}
        opacity={activeId && link.source.id !== activeId && link.target.id !== activeId ? .025 : .2} />
    {/each}
    {#each nodes as node (node.id)}
      <a href={node.singleWork ? '/' + node.singleWork.slug + '/' : '/tags/' + node.id + '/'}
        data-sveltekit-preload-data="off"
        aria-label={node.label + ' — ' + (node.singleWork?.title ?? collectionSize(node))}
        onpointerdown={event => startDrag(event, node.id)} onpointermove={moveDrag}
        onpointerup={endDrag} onpointercancel={endDrag} onlostpointercapture={endDrag}
        onclick={cancelDragClick}
        onmouseenter={() => { hovered = node.id; dismissed = null; }}
        onmouseleave={() => hovered = null}
        onfocus={event => focusNode(event, node.id)} onblur={() => focused = null}
        opacity={activeId && !related.has(node.id) && !selected.includes(node.id) ? .18 : 1}>
        <circle cx={node.x} cy={node.y} r={radius(node)}
          fill={selected.includes(node.id) || activeId === node.id ? '#994721' : '#363c43'}
          stroke="#ece9df" stroke-width="2" />
        <text x={node.x} y={node.y + radius(node) + 16} text-anchor="middle" aria-hidden="true">{node.label}</text>
      </a>
    {/each}
  </svg>
  {#if previewNode}
    <div class={['node-preview', { 'opens-left': previewNode.x >= 500 }]} aria-hidden="true"
      style:--node-x={previewNode.x / 10 + '%'}
      style:--node-y={previewNode.y / 6 + '%'}
      style:--node-radius={radius(previewNode) / 10 + '%'}>
      {#if previewImages.length}
        <div class="node-preview-images">
          {#each previewImages as src (src)}
            <img {src} alt="" />
          {/each}
        </div>
      {/if}
      <div class="node-preview-label">
        {#if previewNode.singleWork}
          <strong>{previewNode.singleWork.title}</strong>
          {#if !previewImages.length && previewNode.singleWork.summary}
            <p class="node-preview-summary">{previewNode.singleWork.summary}</p>
          {/if}
        {:else}
          <strong>{previewNode.label}</strong>
          <span>View {previewNode.totalCount && previewNode.totalCount !== previewNode.count ? 'all ' : ''}{collectionSize(previewNode)}</span>
        {/if}
      </div>
    </div>
  {/if}
</div>

<style>
  .graph-canvas { position: relative; }
  .tag-graph {
    width: 100%;
    height: auto;
    background: #d5d3cb;
    border: 1px solid #999;
    color: #343b43;
    display: block;
  }
  .tag-graph a { touch-action: none; cursor: pointer; }
  .tag-graph a:active { cursor: grabbing; }
  .tag-graph a:focus-visible circle { stroke: #683018; stroke-width: 5; }
  .tag-graph text {
    font: 13px 'IBM Plex Sans', sans-serif;
    fill: #25282c;
    paint-order: stroke;
    stroke: #d5d3cb;
    stroke-width: 3px;
    stroke-linejoin: round;
    user-select: none;
  }
  .graph-toolbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    margin: 1rem 0;
  }
  .graph-toolbar p { margin: 0; font-size: .85rem; max-width: 36rem; }
  .graph-toolbar button { font-size: 1.1rem; white-space: nowrap; padding: .5rem 1rem; }
  .node-preview {
    position: absolute;
    z-index: 1;
    top: clamp(5.5rem, var(--node-y), calc(100% - 5.5rem));
    left: calc(var(--node-x) + var(--node-radius) + .45rem);
    transform: translateY(-50%);
    width: min(39%, 16rem);
    overflow: hidden;
    border: 1px solid #777;
    border-radius: .65rem;
    background: #e1dfd7;
    color: #25282c;
    box-shadow: 0 .3rem .9rem rgb(0 0 0 / 20%);
    pointer-events: none;
  }
  .node-preview.opens-left {
    left: calc(var(--node-x) - var(--node-radius) - .45rem);
    transform: translate(-100%, -50%);
  }
  .node-preview-images { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr); gap: 2px; }
  .node-preview-images img {
    display: block;
    width: 100%;
    aspect-ratio: 1;
    max-height: 7rem;
    object-fit: cover;
    border-radius: 0;
  }
  .node-preview-images img:only-child { aspect-ratio: 16 / 10; }
  .node-preview-label {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: .25rem .55rem;
    overflow-wrap: anywhere;
    padding: .45rem .55rem;
    font-size: .8rem;
    line-height: 1.2;
  }
  .node-preview-summary {
    display: -webkit-box;
    -webkit-box-orient: vertical;
    -webkit-line-clamp: 3;
    line-clamp: 3;
    overflow: hidden;
    margin: 0;
    width: 100%;
    font-weight: 400;
  }
  @media (max-width: 600px) {
    .graph-toolbar { align-items: flex-start; flex-direction: column; gap: .5rem; }
  }
</style>
