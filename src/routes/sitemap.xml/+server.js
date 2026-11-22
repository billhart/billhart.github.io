import { works } from '#lib/server/content.js';
import { graph } from '#lib/server/graph.js';
export const prerender = true;
export function GET() { const paths = ['', 'works/', 'explore/', ...works.map(w => w.slug + '/'), ...graph.nodes.map(n => 'tags/' + n.id + '/')]; return new Response('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+paths.map(p => `<url><loc>https://billh.art/${p}</loc></url>`).join('')+'</urlset>', { headers: { 'Content-Type': 'application/xml' } }); }
