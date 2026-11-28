import { error, redirect } from '@sveltejs/kit';
import aliases from '#lib/server/legacy-aliases.json';
import workRedirects from '#lib/server/work-redirects.json';
import { works } from '#lib/server/content.js';
const paths = new Map(Object.entries(aliases)
  .filter(([path, target]) => path !== target && !Object.hasOwn(workRedirects, path) && !works.some(w => w.slug === path))
  .map(([path, target]) => [path, workRedirects[target] ?? target]));
paths.set('authors/bill-hart', 'my-practice');
paths.set('page/2', 'works');
paths.set('authors/bill-hart/page/2', 'works');
export const prerender = true;
export const entries = () => [...paths.keys()].map(legacy => ({ legacy }));
export function GET({ params }) { const target = paths.get(params.legacy); if (!target) error(404); redirect(308,`/${target}/`); }
