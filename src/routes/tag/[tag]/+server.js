import { error, redirect } from '@sveltejs/kit';
import { tagPageIds, tagRedirects } from '#lib/server/graph.js';
import aliases from '#lib/server/publii-tags.json';
export const prerender = true;
export const entries = () => [...new Set([...tagPageIds, ...Object.keys(aliases)])].map(tag => ({ tag }));
export function GET({ params }) {
  const target = aliases[params.tag] || params.tag;
  if (!tagPageIds.has(target)) error(404);
  redirect(308, tagRedirects.get(target) ?? `/tags/${target}/`);
}
