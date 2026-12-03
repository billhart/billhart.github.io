import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { archiveVideos, r2VideoUrl } from '../src/lib/archive-videos.js';
import workRedirects from '../src/lib/server/work-redirects.json' with { type: 'json' };

const pages = process.argv.includes('--pages');
const root = path.resolve(pages ? 'build-pages' : 'build');
const files = fs.readdirSync(root, { recursive: true }).filter(file => {
  if (!file.endsWith('.html') || file.startsWith('assets/')) return false;
  if (!file.startsWith('media/')) return true;
  // Include the restored viewers while skipping other historical HTML attachments.
  return fs.readFileSync(path.join(root, file), 'utf8').includes('data-zoomify=');
});
const missing = new Map();
for (const file of files) {
  const html = fs.readFileSync(path.join(root,file),'utf8');
  assert.ok(!/\[\[wysiwyg/.test(html), `Unresolved image placeholder: ${file}`);
  for (const match of html.matchAll(/(?:src|href)="([^"#]+)"/g)) {
    const url = match[1].replaceAll('&amp;','&');
    if (/^(?:https?:|mailto:|data:|tel:|javascript:|#)/i.test(url)) continue;
    let resolved;
    try { resolved = decodeURIComponent(new URL(url, 'https://billh.art/'+file.replace(/index.html$/,'')).pathname); } catch { continue; }
    const target = path.join(root,resolved);
    if (!fs.existsSync(target) && !fs.existsSync(path.join(target,'index.html'))) {
      if (!missing.has(resolved)) missing.set(resolved,new Set());
      missing.get(resolved).add(file);
    }
  }
}
const result = [...missing].map(([target,refs])=>({target,from:[...refs]}));
fs.writeFileSync(pages ? 'build-pages-link-report.json' : 'build-link-report.json',JSON.stringify(result,null,2));
console.log(`Checked ${files.length} pages; ${result.length} missing local targets.`);
if (result.length) { console.log(JSON.stringify(result.slice(0,20),null,2)); process.exitCode=1; }
assert.ok(fs.existsSync(path.join(root,'CNAME')));
assert.ok(fs.existsSync(path.join(root,'admin/config.yml')));

if (pages) assert.ok(!fs.existsSync(path.join(root, 'media/video')), 'Pages artifact contains archive video files');
for (const [slug, localPath] of Object.entries(archiveVideos)) {
  const pageSlug = workRedirects[slug] ?? slug;
  const html = fs.readFileSync(path.join(root, pageSlug, 'index.html'), 'utf8');
  const expectedUrl = pages ? r2VideoUrl(localPath) : localPath;
  assert.ok(html.includes(`href="${expectedUrl}"`), `Expected video link on /${pageSlug}/: ${expectedUrl}`);
  if (pages) assert.ok(!html.includes(`="${localPath}"`), `Local video URL in Pages build for /${pageSlug}/`);
  else assert.ok(fs.statSync(path.join(root, localPath)).size > 0, `Missing local preview file: ${localPath}`);
}

const allFiles = fs.readdirSync(root,{recursive:true}).filter(f=>fs.statSync(path.join(root,f)).isFile());
const sizes=allFiles.map(f=>({path:f,bytes:fs.statSync(path.join(root,f)).size}));
assert.ok(sizes.every(f=>f.bytes<100*1024*1024),'A deployed file exceeds GitHub’s 100 MiB limit');
assert.ok(sizes.reduce((sum,f)=>sum+f.bytes,0)<1_000_000_000,'Published site exceeds the 1 GB Pages limit');
console.log(`Static output: ${(sizes.reduce((sum,f)=>sum+f.bytes,0)/1e6).toFixed(1)} MB.`);
