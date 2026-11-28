<script>
  import MediaPreview from './MediaPreview.svelte';

  let { src, title, poster = undefined } = $props();
  let opened = $state(false);
  let failed = $state(false);
  const local = $derived(src.startsWith('/'));
</script>
{#if opened}
  <!-- Original archival recordings do not include caption tracks. -->
  <!-- svelte-ignore a11y_media_has_caption -->
  <video {@attach player => player.focus()} controls playsinline autoplay {poster} aria-label={title} onerror={() => failed = true}>
    <source {src} type="video/mp4" onerror={() => failed = true} />
  </video>
{:else}
  <MediaPreview {poster} label="Play video" onopen={() => opened = true} />
{/if}
{#if failed}<p>Your browser could not play this H.265 video. Open the video file to save it for a compatible player.</p>{/if}
<p class="video-download"><a href={src} download={local ? '' : undefined}>{local ? 'Download' : 'Open'} video (H.265)</a></p>
<style>video{display:block;width:100%;height:auto;background:#222;margin:1.5rem 0 .5rem}.video-download{font-size:.8rem}</style>
