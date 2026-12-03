<script>
  import '../app.css';
  import { afterNavigate } from '$app/navigation';
  import { page } from '$app/state';
  let { children } = $props();
  let menuOpen = $state(false);
  let topBarHeight = $state(0);
  afterNavigate(({ from, to }) => {
    if (from?.url.pathname !== to?.url.pathname) menuOpen = false;
  });
</script>
<svelte:head>
  <link rel="stylesheet" href="/assets/css/style.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
  <link href="https://fonts.googleapis.com/css?family=Amatic+SC:400,700|IBM+Plex+Sans:300,700&display=swap" rel="stylesheet" />
</svelte:head>
<a class="skip-link" href="#content">Skip to content</a>
<div class="site-container" id="top" style:--top-bar-height={topBarHeight ? `${topBarHeight}px` : undefined}>
  <header class="top" bind:offsetHeight={topBarHeight}>
    <a class="logo" href="/" aria-current={page.url.pathname === '/' ? 'page' : undefined}>Bill Hart - Art and Technology</a>
    <button class="menu-toggle" aria-controls="navigation" aria-expanded={menuOpen} onclick={() => menuOpen = !menuOpen}>Menu</button>
    <nav id="navigation" class={['navbar', { open: menuOpen }]} aria-label="Main navigation">
      <ul class="navbar__menu">
        <li class="has-submenu">
          <a href="/my-practice/">About</a>
          <ul class="navbar__submenu">
            <li><a href="/my-practice/">My Practice</a></li>
            <li><a href="/curriculum-vitae/">Curriculum Vitae</a></li>
            <li><a href="/phd/">PhD</a></li>
          </ul>
        </li>
        <li><a href="/explore/">Tag Navigator</a></li>
        <li><a href="/works/">Archive</a></li>
        <li><a href="/tags/art-works/">Art Works</a></li>
        <li><a href="/tags/writing/">Writing</a></li>
        <li><a href="/tags/tinkering/">Tinkering</a></li>
      </ul>
    </nav>
  </header>
  <main id="content" class="main" tabindex="-1">{@render children()}</main>
  <footer class="footer">
    <p class="footer__copyright">© Bill Hart</p>
    <a class="back-top" href="#top">Back to top ↑</a>
  </footer>
</div>
