import { error, redirect } from '@sveltejs/kit';
import { works, findWork } from '#lib/server/content.js';
import aliases from '#lib/server/legacy-aliases.json';
export const entries = () => works.map(({ slug }) => ({ slug }));
export function load({ params }) {
  const work = findWork(params.slug);
  if (!work && aliases[params.slug]) redirect(308,`/${aliases[params.slug]}/`);
  if (!work) error(404,'Work not found');
  return { work };
}
