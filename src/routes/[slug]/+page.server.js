import { error, redirect } from '@sveltejs/kit';
import { works, findWork } from '#lib/server/content.js';
import aliases from '#lib/server/legacy-aliases.json';
import workRedirects from '#lib/server/work-redirects.json';
export const entries = () => [...works.map(work => work.slug), ...Object.keys(workRedirects)].map(slug => ({ slug }));
export function load({ params }) {
  if (Object.hasOwn(workRedirects, params.slug)) redirect(308, `/${workRedirects[params.slug]}/`);
  const work = findWork(params.slug);
  if (!work && Object.hasOwn(aliases, params.slug)) {
    const target = aliases[params.slug];
    redirect(308, `/${workRedirects[target] ?? target}/`);
  }
  if (!work) error(404,'Work not found');
  return { work };
}
