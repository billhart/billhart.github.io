<script>
  import { tagSlug } from '#lib/tags.js';

  let { works, title = 'Works & archive', intro = 'Art, writing, experiments and the connections between them.' } = $props();
  let query = $state('');
  const filtered = $derived(works.filter(work => {
    const text = [work.title, work.summary, ...work.tags, ...work.archiveYearTags].join(' ');
    return text.toLowerCase().includes(query.toLowerCase());
  }));
</script>

<div class="archive-page">
  <header class="archive-header">
    <p class="eyebrow">Bill Hart / Art and Technology</p>
    <h1>{title}</h1>
    <p>{intro}</p>
    <label class="search-label" for="work-search">Search this collection</label>
    <input id="work-search" type="search" bind:value={query} placeholder="A work, an idea, a material…" />
    <p class="result-count" aria-live="polite">{filtered.length} {filtered.length === 1 ? 'entry' : 'entries'}</p>
  </header>
  <div class="work-grid">
    {#each filtered as work (work.slug)}
      <article class="work-card">
        <a class="work-image" href={'/' + work.slug + '/'} tabindex="-1" aria-hidden="true">
          {#if work.featured_image}
            <img src={work.featured_image} alt="" loading="lazy" />
          {:else}
            <div class="type-image">
              <span>{work.vimeo_id ? '▷' : '↗'}</span>
              <span>{work.tags[0] || 'From the archive'}</span>
            </div>
          {/if}
        </a>
        <div class="card-body">
          {#if work.archiveYearTags.length}<p class="eyebrow">{work.archiveYearTags.join(', ')}</p>{/if}
          <h2><a href={'/' + work.slug + '/'}>{work.title}</a></h2>
          <p>{work.summary}</p>
          <div class="card-tags">
            {#each work.tags.slice(0, 3) as tag (tag)}
              <a class="work-lozenge" href={'/tags/' + tagSlug(tag) + '/'}>{tag}</a>
            {/each}
          </div>
        </div>
      </article>
    {/each}
  </div>
  {#if !works.length}
    <p class="empty-state">No works in this collection.</p>
  {:else if !filtered.length}
    <p class="empty-state">No entries match “{query}”. Try a different word.</p>
  {/if}
</div>
