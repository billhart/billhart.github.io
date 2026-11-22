#!/usr/bin/env node
import { spawn, spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import net from 'node:net';

export const root = fileURLToPath(new URL('../', import.meta.url));
export function options(argv) {
  const [mode, ...flags] = argv;
  if (!['preview', 'cms', 'build'].includes(mode)) throw new Error('Use preview, cms, or build. Run with --help for examples.');
  const result = { mode, port: mode === 'cms' ? 5173 : 4173, open: true, deploy: false, dryRun: false };
  for (let i = 0; i < flags.length; i++) {
    const flag = flags[i];
    if (flag === '--no-open') result.open = false;
    else if (flag === '--deploy') result.deploy = true;
    else if (flag === '--dry-run') result.dryRun = true;
    else if (flag === '--port') {
      const value = flags[++i];
      if (!value || !/^\d+$/.test(value) || Number(value) < 1024 || Number(value) > 65535) throw new Error('--port requires an integer from 1024 to 65535.');
      result.port = Number(value);
    } else throw new Error(`Unknown option: ${flag}`);
  }
  if (result.deploy && mode !== 'build') throw new Error('--deploy is only valid with build.');
  return result;
}
function run(command, args, { capture = false } = {}) {
  const result = spawnSync(command, args, { cwd: root, stdio: capture ? ['ignore', 'pipe', 'pipe'] : 'inherit', encoding: 'utf8' });
  if (result.error) throw new Error(`Cannot run ${command}: ${result.error.message}`);
  if (result.status !== 0) throw new Error(`${command} ${args.join(' ')} failed.${capture ? '\n' + result.stderr.trim() : ''}`);
  return result.stdout?.trim();
}
export function deploymentBranch(branch) {
  if (!['master', 'main'].includes(branch)) throw new Error(`Deployment requires master or main. Current branch: ${branch || '(detached HEAD)'}. Review and merge the migration branch first, then switch to the production branch.`);
  return branch;
}
function deploymentPreflight() {
  const branch = deploymentBranch(run('git', ['branch', '--show-current'], { capture: true }));
  if (run('git', ['status', '--porcelain'], { capture: true })) throw new Error('Commit or set aside local changes before deployment. This script does not create commits.');
  const remote = run('git', ['remote', 'get-url', 'origin'], { capture: true });
  if (!/^(https:\/\/github\.com\/|git@github\.com:|ssh:\/\/git@github\.com\/)billhart\/billhart\.github\.io(?:\.git)?$/.test(remote)) throw new Error('origin must point to billhart/billhart.github.io.');
  return branch;
}
async function build(opts) {
  const steps = [['npm', ['run', 'check']], ['npm', ['test']]];
  const python = path.join(root, '.venv/bin/python');
  if (existsSync(python)) steps.push([python, ['-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_*.py']]);
  if (opts.deploy) {
    steps.push(['npm', ['run', 'build:pages']], ['npm', ['run', 'verify:pages']], ['npm', ['run', 'media:check']]);
  } else {
    steps.push(['npm', ['run', 'build']], ['npm', ['run', 'verify']]);
  }
  if (opts.dryRun) {
    console.log('Project:', root);
    for (const [command, args] of steps) console.log(command, ...args);
    if (opts.deploy) console.log('Then: validate clean master/main and origin; git push origin HEAD:refs/heads/<current branch>');
    return;
  }
  const branch = opts.deploy ? deploymentPreflight() : null;
  for (const [command, args] of steps) run(command, args);
  console.log(branch ? '\nGitHub Pages build and R2 videos verified.' : '\nBuild verified. Use Launch Preview.command to view it over HTTP.');
  if (branch) {
    deploymentPreflight();
    // Normal push: no force, no automatic commits or merges. Actions performs deployment.
    run('git', ['push', 'origin', `HEAD:refs/heads/${branch}`]);
    console.log('\nPush completed. Deployment is handled by GitHub Actions, not verified by this script.');
    console.log('Check progress: https://github.com/billhart/billhart.github.io/actions');
    console.log('Pages must use GitHub Actions as its build source in repository Settings → Pages.');
  }
}
function listenable(port) {
  return new Promise(resolve => {
    const server = net.createServer();
    server.once('error', () => resolve(false));
    server.listen(port, '127.0.0.1', () => server.close(() => resolve(true)));
  });
}
async function getText(url) {
  const response = await fetch(url, { signal: AbortSignal.timeout(1500) });
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${url}`);
  return response.text();
}
async function isOurSite(origin) {
  try {
    const [html, config] = await Promise.all([getText(origin), getText(origin + '/admin/config.yml')]);
    return html.includes('Bill Hart') && config.includes('repo: billhart/billhart.github.io');
  } catch { return false; }
}
function openBrowser(url, cms) {
  if (process.platform !== 'darwin') { console.log('Open this address in your browser:', url); return; }
  const args = [];
  if (cms) {
    const app = ['Google Chrome', 'Microsoft Edge', 'Brave Browser', 'Chromium'].find(name => existsSync(`/Applications/${name}.app`));
    if (app) args.push('-a', app);
    else console.log('For local folder editing, open this address in Chrome, Edge, Brave or Chromium.');
  }
  run('open', [...args, url]);
}
async function serve(opts) {
  const origin = `http://127.0.0.1:${opts.port}`;
  const url = origin + (opts.mode === 'cms' ? '/admin/index.html' : '/');
  const script = opts.mode === 'cms' ? 'dev' : 'preview';
  if (opts.dryRun) { console.log(`npm run ${script} -- --port ${opts.port} --strictPort\nOpen ${url}`); return; }
  if (opts.mode === 'preview' && !existsSync(path.join(root, 'build/index.html'))) throw new Error('No production build. Run Build Site.command first.');
  if (!await listenable(opts.port)) {
    if (!await isOurSite(origin)) throw new Error(`Port ${opts.port} is occupied by another service. Choose another with --port NUMBER.`);
    await getText(url);
    console.log(`Using the existing billh.art server: ${url}`);
    if (opts.open) openBrowser(url, opts.mode === 'cms');
    return;
  }
  console.log(opts.mode === 'cms' ? '\nChoose “Work with Local Repository” and select:\n' + root + '\nLocal saves do not publish to GitHub.' : '\nPreview of the most recent build. Rebuild after editing content.');
  console.log(`\n${url}\nKeep this terminal open. Press Control-C to stop.\n`);
  const child = spawn('npm', ['run', script, '--', '--port', String(opts.port), '--strictPort'], { cwd: root, stdio: 'inherit' });
  let ended = false, stopping = false;
  const completion = new Promise((resolve, reject) => {
    child.once('error', error => { ended = true; reject(error); });
    child.once('exit', (code, signal) => { ended = true; if (stopping || code === 0 || signal === 'SIGINT' || signal === 'SIGTERM') resolve(); else reject(new Error(`Server stopped with exit code ${code}.`)); });
  });
  // Attach a handler immediately so an early npm failure is not an unhandled rejection.
  completion.catch(() => {});
  const stop = () => { stopping = true; child.kill('SIGTERM'); };
  process.once('SIGINT', stop); process.once('SIGTERM', stop);
  try {
    let ready = false;
    for (let attempt = 0; attempt < 100 && !ended && !stopping; attempt++) {
      if (await isOurSite(origin)) {
        try { await getText(url); ready = true; break; } catch { /* Wait for the requested page as well. */ }
      }
      await new Promise(resolve => setTimeout(resolve, 200));
    }
    if (!ready && !stopping) { stop(); await completion; throw new Error('The site did not become ready; see the server output above.'); }
    if (ready && opts.open) openBrowser(url, opts.mode === 'cms');
    await completion;
  } finally {
    if (!ended) stop();
    process.removeListener('SIGINT', stop); process.removeListener('SIGTERM', stop);
  }
}
export async function main(argv) {
  if (argv.includes('--help')) {
    console.log('node scripts/site-tools.mjs preview [--port 4173] [--no-open]\nnode scripts/site-tools.mjs cms [--port 5173] [--no-open]\nnode scripts/site-tools.mjs build [--deploy]\nAdd --dry-run to print actions without starting a server, building or pushing.');
    return;
  }
  const opts = options(argv);
  if (!existsSync(path.join(root, 'node_modules')) && !opts.dryRun) throw new Error('Dependencies are missing. Run npm ci in the project folder first.');
  if (opts.mode === 'build') await build(opts); else await serve(opts);
}
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).catch(error => { console.error('\n' + error.message); process.exitCode = 1; });
}
