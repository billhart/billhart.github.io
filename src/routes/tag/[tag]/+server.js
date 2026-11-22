import { error, redirect } from '@sveltejs/kit';
import { graph } from '#lib/server/graph.js';
import aliases from '#lib/server/publii-tags.json';
export const prerender = true;
export const entries = () => [...new Set([...graph.nodes.map(n => n.id), ...Object.keys(aliases)])].map(tag => ({ tag }));
export function GET({ params }) {
  const target = aliases[params.tag] || params.tag;
  if (!graph.nodes.some(n => n.id === target)) error(404);
  redirect(308,`/tags/${target}/`);
}
