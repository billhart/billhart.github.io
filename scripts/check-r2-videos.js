import { archiveVideos, r2VideoUrl } from '../src/lib/archive-videos.js';
import objects from '../archive-video-objects.json' with { type: 'json' };
import { lookup } from 'node:dns/promises';

// A single byte is enough to check that the public host supports seeking and serves
// the expected version. Cancel any unexpected full-file response without reading it.
async function check(path) {
  const expected = objects[path];
  if (!expected) throw new Error(`Missing upload manifest entry for ${path}`);
  const url = r2VideoUrl(path);
  const response = await fetch(url, {
    headers: { Range: 'bytes=0-0' },
    redirect: 'error',
    signal: AbortSignal.timeout(15000)
  });
  try {
    if (response.status !== 206 || response.headers.get('content-range') !== `bytes 0-0/${expected.bytes}`) {
      throw new Error(`${url}: expected partial content for ${expected.bytes} bytes, got HTTP ${response.status} (${response.headers.get('content-range') ?? 'no Content-Range'})`);
    }
    const type = response.headers.get('content-type')?.split(';')[0];
    if (type !== 'video/mp4') throw new Error(`${url}: expected video/mp4, got ${type ?? 'no Content-Type'}`);
  } finally {
    await response.body?.cancel();
  }
}

const paths = [...new Set(Object.values(archiveVideos))];
const host = new URL(r2VideoUrl(paths[0])).hostname;
try {
  await lookup(host);
} catch (error) {
  if (error.code === 'ENOTFOUND') {
    console.error(`${host} does not resolve. In Cloudflare R2, open billhart-media → Settings → Custom Domains, connect ${host}, and wait for Active. Then rerun npm run media:check.`);
    process.exit(1);
  }
  throw error;
}

let failures = 0;
for (let i = 0; i < paths.length; i += 5) {
  const batch = paths.slice(i, i + 5);
  for (const [j, result] of (await Promise.allSettled(batch.map(check))).entries()) {
    if (result.status === 'rejected') {
      failures++;
      console.error(`${batch[j]}: ${result.reason.cause?.message ?? result.reason.message}`);
    }
  }
}
if (failures) {
  console.error(`${failures} of ${paths.length} R2 videos failed verification. Finish the bucket upload and custom domain setup before deploying.`);
  process.exitCode = 1;
} else {
  console.log(`Verified public byte-range playback for all ${paths.length} R2 videos.`);
}
