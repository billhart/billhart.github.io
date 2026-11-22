<script>
  let { id, title = 'Video documentation', ratio = '16 / 9' } = $props();
  let loaded = $state(false);
  const validId = $derived(/^\d+$/.test(String(id)));
</script>
{#if validId}
  <div class="vimeo-embed" style:aspect-ratio={ratio}>
    {#if loaded}
      <iframe src={`https://player.vimeo.com/video/${id}?dnt=1`} {title} allow="fullscreen; picture-in-picture" allowfullscreen></iframe>
    {:else}
      <button onclick={() => loaded = true}><span aria-hidden="true">▷</span> Play video<span class="video-note">Loads the Vimeo player</span></button>
    {/if}
  </div>
  <p class="video-link"><a href={`https://vimeo.com/${id}`}>Watch on Vimeo ↗</a></p>
{/if}
<style>
.vimeo-embed{width:100%;background:#22252a;position:relative;margin:1.5rem 0 .4rem;color:white}.vimeo-embed iframe{border:0;width:100%;height:100%;position:absolute;inset:0}.vimeo-embed button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.6rem;width:100%;height:100%;background:transparent;color:white;border:1px solid #555;font-size:1.6rem}.vimeo-embed button>span:first-child{font-size:3rem}.video-note,.video-link{font: .8rem 'IBM Plex Sans',sans-serif}
</style>
