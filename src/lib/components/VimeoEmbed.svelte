<script>
  import MediaPreview from './MediaPreview.svelte';

  let { id, title = 'Video documentation', ratio = '16 / 9', poster = undefined } = $props();
  let loaded = $state(false);
  const validId = $derived(/^\d+$/.test(String(id)));
</script>
{#if validId}
  {#if loaded}
    <div class="vimeo-embed" style:aspect-ratio={ratio}>
      <iframe {@attach player => player.focus()} src={`https://player.vimeo.com/video/${id}?dnt=1&autoplay=1`} {title}
        allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>
    </div>
  {:else}
    <MediaPreview {poster} label="Play video" onopen={() => loaded = true} />
  {/if}
  <p class="video-link"><a href={`https://vimeo.com/${id}`}>Watch on Vimeo ↗</a></p>
{/if}
<style>
.vimeo-embed { width: 100%; background: #22252a; position: relative; }
.vimeo-embed iframe { border: 0; width: 100%; height: 100%; position: absolute; inset: 0; }
.video-link { font: .8rem 'IBM Plex Sans', sans-serif; }
</style>
