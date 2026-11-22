<script>
  import { onMount } from 'svelte';
  import { forceSimulation, forceLink, forceManyBody, forceCenter, forceCollide } from 'd3-force';
  let { graph } = $props();
  let nodes = $state([]), links = $state([]), hovered = $state(null), paused = $state(false);
  let svg, simulation, activeDrag = null, moved = false, publish;
  const related = $derived(new Set(hovered ? [hovered, ...graph.links.filter(l => l.source === hovered || l.target === hovered).flatMap(l => [l.source,l.target])] : []));
  const radius = n => 6 + Math.sqrt(n.count) * 3;
  onMount(() => {
    // d3 mutates plain simulation objects; publish immutable snapshots to Svelte.
    const ns = graph.nodes.map(n => ({ ...n })), ls = graph.links.map(l => ({ ...l }));
    publish = () => {
      for (const n of ns) { n.x = Math.max(60,Math.min(940,n.x)); n.y = Math.max(40,Math.min(560,n.y)); }
      nodes = ns.map(n => ({ ...n })); links = ls.map(l => ({ ...l, source: { ...l.source }, target: { ...l.target } }));
    };
    simulation = forceSimulation(ns).force('link',forceLink(ls).id(n => n.id).distance(l => 130 / Math.sqrt(l.weight)).strength(.12)).force('charge',forceManyBody().strength(-230)).force('center',forceCenter(500,300)).force('collide',forceCollide(n => radius(n)+18)).on('tick',publish);
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { simulation.stop(); simulation.tick(250); publish(); paused = true; }
    return () => simulation.stop();
  });
  function point(event) { const p = svg.createSVGPoint(); p.x = event.clientX; p.y = event.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); }
  function start(event,node) {
    if (event.button !== 0) return;
    activeDrag = simulation.nodes().find(n => n.id === node.id); moved = false;
    activeDrag.fx = node.x; activeDrag.fy = node.y; event.currentTarget.setPointerCapture(event.pointerId);
    if (!paused) simulation.alphaTarget(.2).restart();
  }
  function move(event) { if (!activeDrag) return; const p = point(event); if (Math.hypot(p.x-activeDrag.fx,p.y-activeDrag.fy)>3) moved = true; activeDrag.fx = p.x; activeDrag.fy = p.y; if (paused) { simulation.tick(); publish(); } }
  function end() { if (!activeDrag) return; activeDrag.fx = null; activeDrag.fy = null; activeDrag = null; simulation.alphaTarget(0); }
  function toggle() { paused = !paused; if (paused) simulation?.stop(); else simulation?.alpha(.3).restart(); }
</script>
<div class="graph-toolbar"><p>Drag to rearrange. Focus or hover to trace connections. Select a tag to explore.</p><button onclick={toggle}>{paused ? 'Resume motion' : 'Pause motion'}</button></div>
<svg bind:this={svg} viewBox="0 0 1000 600" class="tag-graph" role="group" aria-label="Interactive tag connections">
  <title>Connected themes in Bill Hart’s archive</title>
  {#each links as link}<line x1={link.source.x} y1={link.source.y} x2={link.target.x} y2={link.target.y} stroke="currentColor" stroke-width={Math.min(5,Math.sqrt(link.weight))} opacity={hovered && link.source.id !== hovered && link.target.id !== hovered ? .025 : .2} />{/each}
  {#each nodes as node}<a href={`/tags/${node.id}/`} aria-label={`${node.label}, ${node.count} entries`} onpointerdown={e => start(e,node)} onpointermove={move} onpointerup={end} onpointercancel={end} onclick={e => { if (moved) { e.preventDefault(); moved = false; } }} onmouseenter={() => hovered = node.id} onmouseleave={() => hovered = null} onfocus={() => hovered = node.id} onblur={() => hovered = null} opacity={hovered && !related.has(node.id) ? .18 : 1}>
    <circle cx={node.x} cy={node.y} r={radius(node)} fill={hovered === node.id ? '#bd5a32' : '#363c43'} stroke="#ece9df" stroke-width="2" />
    <text x={node.x} y={node.y + radius(node) + 16} text-anchor="middle">{node.label}</text><title>{node.label} · {node.count} entries</title>
  </a>{/each}
</svg>
<style>.tag-graph{width:100%;height:auto;background:#d5d3cb;border:1px solid #999;color:#343b43;display:block}.tag-graph a{touch-action:none;cursor:grab}.tag-graph a:focus circle{stroke:#bd5a32;stroke-width:5}.tag-graph text{font:13px 'IBM Plex Sans',sans-serif;fill:#25282c;paint-order:stroke;stroke:#d5d3cb;stroke-width:3px;stroke-linejoin:round}.graph-toolbar{display:flex;justify-content:space-between;align-items:center;gap:1rem;margin:1rem 0}.graph-toolbar p{font-size:.85rem;max-width:36rem}.graph-toolbar button{font-size:1.1rem;white-space:nowrap;padding:.5rem 1rem}@media(max-width:600px){.tag-graph{min-height:380px}.graph-toolbar{align-items:flex-start;flex-direction:column}}</style>
