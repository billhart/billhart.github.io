<script>
  let { src, title } = $props();
  let failed = $state(false);
  const local = $derived(src.startsWith('/'));
</script>
<!-- Original archival recordings do not include caption tracks. -->
<!-- svelte-ignore a11y_media_has_caption -->
<video controls playsinline preload="metadata" aria-label={title} onerror={() => failed = true}>
  <source {src} type="video/mp4" onerror={() => failed = true} />
</video>
{#if failed}<p>Your browser could not play this H.265 video. Open the video file to save it for a compatible player.</p>{/if}
<p class="video-download"><a href={src} download={local ? '' : undefined}>{local ? 'Download' : 'Open'} video (H.265)</a></p>
<style>video{display:block;width:100%;height:auto;background:#222;margin:1.5rem 0 .5rem}.video-download{font-size:.8rem}</style>
