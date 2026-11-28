<script>
  import { tick } from 'svelte';
  import TagForceGraph from '#lib/components/TagForceGraph.svelte';
  import { buildGraph, tagSlug } from '#lib/tags.js';

  let { data } = $props();

  const pageSize = 12;
  const taggedWorks = $derived(data.works.map(work => ({
    ...work,
    tagIds: new Set(work.tags.map(tagSlug))
  })));
  const years = $derived(data.works.flatMap(work => work.years));
  const minYear = $derived(years.length ? Math.min(...years) : null);
  const maxYear = $derived(years.length ? Math.max(...years) : null);
  const allTags = $derived(data.graph.nodes);
  const tagsById = $derived(new Map(allTags.map(tag => [tag.id, tag])));
  let selected = $state([]);
  let tagSearch = $state('');
  let from = $state(null);
  let to = $state(null);
  let limit = $state(pageSize);

  const startYear = $derived(from ?? minYear);
  const endYear = $derived(to ?? maxYear);
  const yearFilterActive = $derived(startYear !== minYear || endYear !== maxYear);
  const hasFilters = $derived(selected.length > 0 || yearFilterActive);
  const search = $derived(tagSearch.trim().toLowerCase());
  const offeredTags = $derived(allTags.filter(tag => !selected.includes(tag.id) &&
    (tag.label.toLowerCase().includes(search) || tag.id.includes(search))));
  const matches = $derived(hasFilters ? taggedWorks.filter(work =>
    selected.every(id => work.tagIds.has(id)) &&
    (!yearFilterActive || work.years.some(year => year >= startYear && year <= endYear))
  ) : taggedWorks);
  const graph = $derived.by(() => {
    const visible = hasFilters ? buildGraph(matches) : data.graph;
    return {
      nodes: visible.nodes.map(node => {
        const tag = tagsById.get(node.id);
        const work = tag.count === 1 ? matches.find(work => work.tagIds.has(node.id)) : undefined;
        return {
          ...node,
          label: tag.label,
          totalCount: tag.count,
          singleWork: work ? { slug: work.slug, title: work.title, summary: work.summary } : undefined
        };
      }),
      links: visible.links
    };
  });

  const previews = $derived(new Map(graph.nodes.map(({ id }) => {
    const images = [...new Set(matches
      .filter(work => work.previewImage && work.tagIds.has(id))
      .map(work => work.previewImage))];
    // The matches are ordered by year. Sample across the archive rather than
    // taking consecutive images from the newest series.
    const sample = images.length > 3
      ? [images[0], images[Math.floor(images.length / 2)], images.at(-1)]
      : images;
    return [id, sample];
  })));

  function toggleTag(id) {
    selected = selected.includes(id) ? selected.filter(tag => tag !== id) : [...selected, id];
    limit = pageSize;
  }

  async function toggleTagButton(event, id) {
    toggleTag(id);
    if (event.detail === 0) {
      await tick();
      (document.getElementById('tag-option-' + id) ?? document.getElementById('tag-search'))?.focus();
    }
  }

  function setStart(input) {
    const year = Math.min(input.valueAsNumber, endYear);
    input.valueAsNumber = year;
    from = year;
    limit = pageSize;
  }

  function setEnd(input) {
    const year = Math.max(input.valueAsNumber, startYear);
    input.valueAsNumber = year;
    to = year;
    limit = pageSize;
  }

  function resetFilters() {
    selected = [];
    tagSearch = '';
    from = null;
    to = null;
    limit = pageSize;
  }
</script>

<svelte:head>
  <title>Tag navigator — Bill Hart</title>
  <meta name="description" content="Explore the connections between Bill Hart’s artworks and ideas." />
</svelte:head>

<div class="archive-page graph-page">
  <header class="archive-header">
    <h1>Tag navigator</h1>
    <p>Larger circles mark recurring themes. Lines connect tags that appear together.</p>
  </header>

  <div class="filter-panel">
    <fieldset>
      <legend>Tags</legend>
      <p class="filter-hint">Works must match every selected tag.</p>
      <label class="filter-label" for="tag-search">Find a tag</label>
      <input id="tag-search" type="search" bind:value={tagSearch} />
      {#if selected.length}
        <ul class="tag-buttons selected-tags" aria-label="Selected tags">
          {#each selected as id (id)}
            <li>
              <button type="button" id={'tag-option-' + id} class="work-lozenge tag-button is-selected"
                aria-label={'Remove ' + tagsById.get(id).label} onclick={event => toggleTagButton(event, id)}>
                {tagsById.get(id).label} <span aria-hidden="true">×</span>
              </button>
            </li>
          {/each}
        </ul>
      {/if}
      {#if offeredTags.length}
        <ul class="tag-buttons available-tags" aria-label="Available tags">
          {#each offeredTags as tag (tag.id)}
            <li>
              <button type="button" id={'tag-option-' + tag.id} class="work-lozenge tag-button"
                onclick={event => toggleTagButton(event, tag.id)}>{tag.label}</button>
            </li>
          {/each}
        </ul>
      {:else}
        <p class="filter-hint no-tags">{search ? 'No other tags match your search.' : 'All tags are selected.'}</p>
      {/if}
    </fieldset>

    {#if minYear !== null && minYear < maxYear}
      <fieldset>
        <legend>Work years</legend>
        <p class="filter-hint">Narrow the range to find works with a matching year tag.</p>
        <div class="year-filter">
          <label class="filter-label" for="from-year">From year <span aria-hidden="true">{startYear}</span></label>
          <input id="from-year" type="range" min={minYear} max={maxYear} value={startYear}
            oninput={event => setStart(event.currentTarget)} />
        </div>
        <div class="year-filter">
          <label class="filter-label" for="to-year">To year <span aria-hidden="true">{endYear}</span></label>
          <input id="to-year" type="range" min={minYear} max={maxYear} value={endYear}
            oninput={event => setEnd(event.currentTarget)} />
        </div>
      </fieldset>
    {/if}

    <div class="filter-actions">
      <div class="filter-status">
        <p role="status">{matches.length} {matches.length === 1 ? 'work' : 'works'}</p>
        {#if matches.length && graph.nodes.length}
          <a href="#matching-works">View works ↓</a>
        {/if}
      </div>
      <button type="button" class="plain-button" disabled={!hasFilters && !tagSearch} onclick={resetFilters}>
        Reset filters
      </button>
    </div>
  </div>

  <div hidden={!graph.nodes.length}>
    <TagForceGraph {graph} {selected} {previews} />
  </div>

  <section class="matching-works" id="matching-works" aria-labelledby="works-heading">
    <h2 id="works-heading">{hasFilters ? 'Matching works' : 'Works'}</h2>
    {#if matches.length}
      <ul class="work-results">
        {#each matches.slice(0, limit) as work (work.slug)}
          <li>
            <a href={'/' + work.slug + '/'}>{work.title}</a>
            {#if work.years.length}<span>{work.years.join(', ')}</span>{/if}
          </li>
        {/each}
      </ul>
      {#if matches.length > limit}
        <button type="button" class="plain-button" onclick={() => limit += pageSize}>Show more works</button>
      {/if}
    {:else}
      <p>No works match these filters. Try removing a tag or widening the year range.</p>
    {/if}
  </section>

  <details class="browse-tags">
    <summary>Browse individual tag pages</summary>
    <nav class="tag-index" aria-label="Individual tag pages">
      {#each allTags as tag (tag.id)}
        <a class="work-lozenge" href={'/tags/' + tag.id + '/'}>{tag.label}<span>{tag.count}</span></a>
      {/each}
    </nav>
  </details>
</div>

<style>
  .graph-page .archive-header { margin-bottom: 1.5rem; }
  .filter-panel {
    display: grid;
    grid-template-columns: minmax(0, 3fr) minmax(12rem, 2fr);
    gap: 1.2rem 2rem;
    padding: clamp(1rem, 2vw, 1.6rem);
    border: 1px solid #888;
    background: #c4c3bd;
  }
  fieldset { min-width: 0; border: 0; margin: 0; padding: 0; }
  .filter-panel legend { margin: 0; padding: 0; font-size: 1.05rem; font-weight: 700; }
  .filter-hint { font-size: .85rem; margin: .35rem 0 .75rem; }
  .filter-label { display: block; font-size: .85rem; margin-bottom: .35rem; }
  #tag-search { background: #d5d3cb; padding: .45rem .65rem; }
  .tag-buttons {
    display: flex;
    flex-wrap: wrap;
    align-content: start;
    gap: .45rem;
    padding: .35rem;
    margin: .45rem -.35rem 0;
    list-style: none;
  }
  .available-tags { max-height: 8.25rem; overflow-y: auto; }
  .plain-button {
    background: transparent;
    border: 1px solid #666864;
    box-shadow: none;
    color: inherit;
    cursor: pointer;
    font: inherit;
    font-size: .85rem;
    line-height: 1.2;
    margin: 0;
    padding: .4rem .65rem;
    text-transform: none;
  }
  .tag-button {
    box-shadow: none;
    cursor: pointer;
    font-family: inherit;
    margin: 0;
    text-transform: none;
  }
  .plain-button:enabled:hover { background: #d5d3cb; }
  .tag-button.is-selected { background: #843b21; border-color: #843b21; color: #e1d7cd; }
  .tag-button.is-selected:hover { background: #683018; }
  .tag-button span { margin-left: .25rem; }
  .plain-button:disabled { opacity: .55; cursor: default; }
  .year-filter { margin: .75rem 0 1rem; }
  .year-filter .filter-label { display: flex; justify-content: space-between; }
  .year-filter span { font-weight: 700; font-variant-numeric: tabular-nums; }
  input[type='range'] { display: block; width: 100%; margin: 0; accent-color: #994721; cursor: pointer; }
  .filter-actions, .filter-status { display: flex; align-items: center; gap: .85rem; }
  .filter-actions {
    grid-column: 1 / -1;
    justify-content: space-between;
    border-top: 1px solid #9a9992;
    padding-top: .85rem;
  }
  .filter-status p { margin: 0; font-weight: 700; }
  .filter-status a, .work-results a { color: #25282c; }
  .filter-status a:hover, .work-results a:hover { color: #683018; }
  .filter-status a { font-size: .85rem; text-decoration: underline; text-underline-offset: .15em; }
  .matching-works { margin-top: 2rem; scroll-margin-top: 1rem; }
  .matching-works h2 { font-size: 2.6rem; margin-bottom: .75rem; }
  .work-results { list-style: none; padding: 0; margin: 0; }
  .work-results li {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 1rem;
    padding: .5rem 0;
    border-bottom: 1px solid #888;
  }
  .work-results a { text-decoration: underline; text-underline-offset: .15em; }
  .work-results span { font-size: .85rem; font-variant-numeric: tabular-nums; }
  .matching-works .plain-button { margin-top: 1rem; }
  .browse-tags { margin-top: 2rem; }
  .browse-tags summary { cursor: pointer; font-weight: 700; }
  .browse-tags .tag-index { margin-top: .6rem; }
  .tag-index .work-lozenge { min-width: 0; overflow-wrap: anywhere; }
  @media (max-width: 640px) {
    .filter-panel { grid-template-columns: 1fr; }
    .filter-actions { flex-wrap: wrap; }
  }
</style>
