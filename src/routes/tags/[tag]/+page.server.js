import { error } from '@sveltejs/kit';
import { works } from '#lib/server/content.js';
import { graph } from '#lib/server/graph.js';
import { tagSlug } from '#lib/tags.js';
export const entries = () => graph.nodes.map(n => ({ tag: n.id }));
export function load({ params }) { const tag = graph.nodes.find(t => t.id === params.tag); if (!tag) error(404,'Tag not found'); return { tag, works: works.filter(w => w.tags.some(t => tagSlug(t) === params.tag)) }; }
