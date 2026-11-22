<script>
  import '../app.css';
  import { page } from '$app/state';
  let { children } = $props();
  let menuOpen = $state(false);
  $effect(() => { page.url.pathname; menuOpen = false; });
</script>
<svelte:head>
  <link rel="stylesheet" href="/assets/css/style.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
  <link href="https://fonts.googleapis.com/css?family=Amatic+SC:400,700|IBM+Plex+Sans:300,700&display=swap" rel="stylesheet" />
</svelte:head>
<a class="skip-link" href="#content">Skip to content</a>
<div class="site-container">
  <header class="top" id="top">
    <a class="logo" href="/">Bill Hart - Art and Technology</a>
    <button class="menu-toggle" aria-controls="navigation" aria-expanded={menuOpen} onclick={() => menuOpen = !menuOpen}>Menu</button>
    <nav id="navigation" class="navbar" class:open={menuOpen} aria-label="Main navigation">
      <ul class="navbar__menu">
        <li><a href="/" aria-current={page.url.pathname === '/' ? 'page' : undefined}>home</a></li>
        <li class="has-submenu"><a href="/my-practice/">about</a><ul class="navbar__submenu"><li><a href="/my-practice/">My Practice</a></li><li><a href="/curriculum-vitae/">Curriculum Vitae</a></li><li><a href="/phd/">PhD</a></li></ul></li>
        <li><a href="/works/">art works & archive</a></li>
        <li><a href="/explore/">tag navigator</a></li>
        <li><a href="/services/">services</a></li>
        <li><a href="/tags/tinkering/">tinkering</a></li>
      </ul>
    </nav>
  </header>
  <main id="content" class="main">{@render children()}</main>
  <footer class="footer"><div class="footer__copyright"><p>© Bill Hart · <a href="/works/">Archive</a> · <a href="/explore/">Explore connections</a> · <a href="https://vimeo.com/billhart">Vimeo</a></p></div><a class="back-top" href="#top">Back to top ↑</a></footer>
</div>
