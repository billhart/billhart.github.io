import matter from 'gray-matter';
import { r2VideoUrl, archiveVideos } from '../archive-videos.js';
const files = import.meta.glob('/src/content/works/*.md', { query: '?raw', import: 'default', eager: true });
export const works = Object.entries(files).map(([path, raw]) => {
  const { data, content } = matter(raw);
  const slug = path.split('/').pop().replace(/\.md$/, '');
  if (!data.title || !Array.isArray(data.tags)) throw new Error(`Invalid work: ${path}`);
  if (import.meta.env.BILLH_PAGES_BUILD && data.video_file && archiveVideos[slug] === data.video_file) {
    data.video_file = r2VideoUrl(data.video_file);
  }
  const normalizeDate = value => value instanceof Date ? value.toISOString().slice(0,10) : String(value || '');
  return { ...data, has_inline_vimeo: content.includes('<VimeoEmbed'), slug, date: normalizeDate(data.date), updated: normalizeDate(data.updated) };
}).sort((a,b) => b.date.localeCompare(a.date) || a.title.localeCompare(b.title));
export const findWork = slug => works.find(work => work.slug === slug);
