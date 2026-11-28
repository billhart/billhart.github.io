<script>
  let { poster = undefined, label, href = undefined, onopen = undefined } = $props();
</script>

{#snippet preview()}
  {#if poster}<img src={poster} alt="" loading="lazy" />{/if}
  <span>{label}</span>
{/snippet}

{#if href}
  <a class="media-preview" {href}>{@render preview()}</a>
{:else}
  <button type="button" class="media-preview" onclick={onopen}>{@render preview()}</button>
{/if}

<style>
  .media-preview {
    position: relative;
    display: block;
    width: 100%;
    margin: 0;
    padding: 0;
    overflow: hidden;
    border: 0;
    border-radius: .85rem;
    background: #24282c;
    color: #fff;
    font: 600 .9rem 'IBM Plex Sans', sans-serif;
    text-align: left;
    text-decoration: none;
    text-transform: none;
    cursor: pointer;
  }

  .media-preview img {
    display: block;
    width: 100%;
    max-height: min(52vh, 28rem);
    object-fit: cover;
    border-radius: 0;
  }

  .media-preview span {
    display: inline-block;
    padding: .55rem .8rem;
  }

  .media-preview img + span {
    position: absolute;
    inset: auto auto .65rem .65rem;
    border-radius: .4rem;
    background: #24282c;
  }

  .media-preview:hover span {
    color: #fff;
    text-decoration: underline;
    text-underline-offset: .15em;
  }
</style>
