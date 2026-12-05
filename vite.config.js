import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';
import adapter from '@sveltejs/adapter-static';
import { mdsvex } from 'mdsvex';
import { rm } from 'node:fs/promises';
import accessibleImages from './scripts/accessible-images.js';

export default defineConfig(() => {
  const pages = process.env.BILLH_PAGES_BUILD === '1';
  const output = pages ? 'build-pages' : 'build';
  const staticAdapter = adapter({ pages: output, strict: true });
  return {
    server: {
      watch: {
        // Serve archive media from disk without watching every tile and generated copy.
        usePolling: false,
        ignored: [
          '**/static/media/archive/**',
          '**/build/**',
          '**/build-pages/**',
          '**/.svelte-kit/**',
          '**/.svelte-kit-pages/**',
          '**/.venv/**'
        ]
      }
    },
    define: { 'import.meta.env.BILLH_PAGES_BUILD': JSON.stringify(pages) },
    plugins: [sveltekit({
      extensions: ['.svelte', '.md'],
      preprocess: [mdsvex({ extensions: ['.md'], rehypePlugins: [accessibleImages] })],
      outDir: pages ? '.svelte-kit-pages' : '.svelte-kit',
      adapter: {
        ...staticAdapter,
        async adapt(builder) {
          await staticAdapter.adapt(builder);
          if (pages) await rm(`${output}/media/video`, { recursive: true, force: true });
        }
      },
      prerender: { entries: ['*'] }
    })]
  };
});
