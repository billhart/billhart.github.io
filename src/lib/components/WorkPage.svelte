<script>
  import VimeoEmbed from './VimeoEmbed.svelte';
  import ArchiveVideo from './ArchiveVideo.svelte';
  import MediaPreview from './MediaPreview.svelte';
  import { tagSlug } from '#lib/tags.js';
  let { work, Content } = $props();

  const poster = $derived(work.media_poster || work.featured_image);
  const footerTags = $derived([...work.archiveYearTags, ...work.tags]);
</script>
<svelte:head><title>{work.title} — Bill Hart</title><meta name="description" content={work.summary || work.title} /><link rel="canonical" href={`https://billh.art/${work.slug === 'front-page' ? '' : work.slug + '/'}`} /><meta property="og:title" content={work.title} />{#if work.featured_image}<meta property="og:image" content={`https://billh.art${work.featured_image}`} />{/if}</svelte:head>

<article class="post">
  <div class="main__left"><div class={['hero', { 'hero--plain': !work.featured_image }]}>
    {#if work.featured_image}
      <figure class="hero__image">
        <div class="hero-artwork">
          <img class="hero__image-img" src={work.featured_image} alt={work.title} fetchpriority="high" />
        </div>
        {#if work.image_caption}<figcaption>{work.image_caption}</figcaption>{/if}
      </figure>
    {/if}
    <header class="hero__content">
      <div class="wrapper">
        <h1 class="work-title">{work.title}</h1>
        {#if work.archiveYearTags.length && work.slug !== 'front-page'}
          <p class="work-years">
            {#each work.archiveYearTags as year (year)}
              <a class="work-lozenge" href={'/tags/' + year + '/'}>{year}</a>
            {/each}
          </p>
        {/if}
      </div>
    </header>
  </div></div>
  <div class="main__right"><div class="wrapper post__entry">
    {#if work.zoom_viewer || (work.vimeo_id && !work.has_inline_vimeo) || (work.video_file && !work.vimeo_id)}
      {#key work.slug}
        <div class="work-media">
          {#if work.zoom_viewer}
            <MediaPreview href={work.zoom_viewer} {poster} label="Zoom into the print" />
          {:else if work.vimeo_id}
            <VimeoEmbed id={work.vimeo_id} title={work.title} {poster} />
          {:else}
            <ArchiveVideo src={work.video_file} title={work.title} {poster} />
          {/if}
        </div>
      {/key}
    {/if}
    <div class="work-copy">
      <Content />
      {#if work.archive_video && !work.video_file && !work.vimeo_id}<p class="archive-video-note">This archived video is not yet available online.</p>{/if}
      {#if work.video_file && work.vimeo_id}<p><a href={work.video_file} download={work.video_file.startsWith('/') ? '' : undefined}>{work.video_file.startsWith('/') ? 'Download' : 'Open'} archived video (H.265)</a></p>{/if}
    </div>
    {#if footerTags.length}
      <nav class="work-tags" aria-label="Tags">
        {#each footerTags as tag (tag)}
          <a class="work-lozenge" href={`/tags/${tagSlug(tag)}/`}>{tag}</a>
        {/each}
      </nav>
    {/if}
    {#if work.slug === 'front-page'}<p class="archive-entry"><a href="/works/">Browse the works & archive →</a><br /><a href="/explore/">Explore the tag navigator →</a></p>{/if}
  </div></div>
</article>

<style>
  .hero__image::after {
    content: none;
  }

  .hero-artwork {
    position: absolute;
    inset: 0;
  }

  .hero-artwork::after {
    content: '';
    position: absolute;
    inset: 40% 0 0;
    background: linear-gradient(transparent, rgb(0 0 0 / 65%));
  }

  .hero__image-img {
    border-radius: 0;
  }

  @media (width > 720px) {
    .hero__image {
      width: 200%;
      right: auto;
      pointer-events: none;
    }

    .hero-artwork {
      mask-image: linear-gradient(to right, #000, rgb(0 0 0 / 24%) 54%, transparent);
    }

    .hero__image figcaption {
      right: calc(50% + 1vw);
    }

    .main__right {
      position: relative;
      z-index: 1;
    }

    .work-media :global(:is(.video-download, .video-link)) {
      width: fit-content;
      padding: .25rem .65rem;
      border-radius: .35rem;
      background: rgb(207 207 202 / 86%);
    }

    .work-media :global(:is(.video-download, .video-link) a) { color: #17181e; }
  }

  .work-copy:global(:has(> *)) {
    padding: 1.1rem 1.25rem;
    border-radius: .85rem;
    background: rgb(207 207 202 / 86%);
  }

  .work-copy :global(a:not(.media-preview)) { color: #17181e; }

  .work-title {
    color: #fff;
    text-shadow: 0 1px 5px rgb(0 0 0 / 75%), 0 2px 14px rgb(0 0 0 / 50%);
  }

  .work-media { margin: 1.25rem 0; }
  .work-years { display: flex; flex-wrap: wrap; gap: .5rem; }
</style>
