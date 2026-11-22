<script>
  import VimeoEmbed from './VimeoEmbed.svelte';
  import ArchiveVideo from './ArchiveVideo.svelte';
  import { tagSlug } from '#lib/tags.js';
  let { work, Content } = $props();
</script>
<svelte:head><title>{work.title} — Bill Hart</title><meta name="description" content={work.summary || work.title} /><link rel="canonical" href={`https://billh.art/${work.slug === 'front-page' ? '' : work.slug + '/'}`} /><meta property="og:title" content={work.title} />{#if work.featured_image}<meta property="og:image" content={`https://billh.art${work.featured_image}`} />{/if}</svelte:head>
<article class="post">
  <div class="main__left"><div class="hero" class:hero--plain={!work.featured_image}>
    {#if work.featured_image}<figure class="hero__image hero__image--overlay"><img class="hero__image-img" src={work.featured_image} alt={work.title} fetchpriority="high" />{#if work.image_caption}<figcaption>{work.image_caption}</figcaption>{/if}</figure>{/if}
    <header class="hero__content"><div class="wrapper"><h1>{work.title}</h1>{#if work.date && work.slug !== 'front-page'}<p><time datetime={work.date}>{work.date.slice(0,4)}</time></p>{/if}</div></header>
  </div></div>
  <div class="main__right"><div class="wrapper post__entry"><Content />
    {#if work.vimeo_id && !work.has_inline_vimeo}<VimeoEmbed id={work.vimeo_id} title={work.title} />{/if}
    {#if work.video_file && !work.vimeo_id}<ArchiveVideo src={work.video_file} title={work.title} />{:else if work.archive_video && !work.vimeo_id}<p class="archive-video-note">This archived video is not yet available online.</p>{/if}
    {#if work.video_file && work.vimeo_id}<p><a href={work.video_file} download={work.video_file.startsWith('/') ? '' : undefined}>{work.video_file.startsWith('/') ? 'Download' : 'Open'} archived video (H.265)</a></p>{/if}
    {#if work.tags.length}<nav class="work-tags" aria-label="Tags">{#each work.tags as tag}<a href={`/tags/${tagSlug(tag)}/`}>{tag}</a>{/each}</nav>{/if}
    {#if work.slug === 'front-page'}<p class="archive-entry"><a href="/works/">Browse the works & archive →</a><br /><a href="/explore/">Explore the tag navigator →</a></p>{/if}
  </div></div>
</article>
