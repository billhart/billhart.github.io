import { spawnSync } from 'node:child_process';

// SvelteKit loads Vite's config again when prerendering in a child process.
const result = spawnSync(process.execPath, ['node_modules/vite/bin/vite.js', 'build'], {
  env: { ...process.env, BILLH_PAGES_BUILD: '1' },
  stdio: 'inherit'
});
if (result.error) throw result.error;
process.exitCode = result.status ?? 1;
