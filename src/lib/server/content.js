import matter from 'gray-matter';
import { r2VideoUrl, archiveVideos } from '../archive-videos.js';
import { isYearTag, topicTags } from '../tags.js';
import workRedirects from './work-redirects.json';
const files = import.meta.glob('/src/content/works/*.md', { query: '?raw', import: 'default', eager: true });
const activeFiles = Object.entries(files)
  .filter(([path]) => !Object.hasOwn(workRedirects, path.split('/').pop().replace(/\.md$/, '')));
export const works = activeFiles.map(([path, raw]) => {
  const { data, content } = matter(raw);
  const slug = path.split('/').pop().replace(/\.md$/, '');
  if (!data.title || !Array.isArray(data.tags)) throw new Error(`Invalid work: ${path}`);
  if (import.meta.env.BILLH_PAGES_BUILD && data.video_file && archiveVideos[slug] === data.video_file) {
    data.video_file = r2VideoUrl(data.video_file);
  }
  const previewImage = data.featured_image ||
    content.match(/!\[[^\]\n]*\]\(<?(\/media\/[^<>\n)]+?\.(?:avif|gif|jpe?g|png|webp))>?(?: +"[^"\n]*")?\)/i)?.[1];
  return {
    ...data,
    slug,
    previewImage,
    tags: topicTags(data.tags),
    archiveYearTags: [...new Set(data.tags.filter(isYearTag).map(tag => String(tag).trim()))].sort(),
    has_inline_vimeo: content.includes('<VimeoEmbed')
  };
}).sort((a, b) => (b.archiveYearTags.at(-1) ?? '').localeCompare(a.archiveYearTags.at(-1) ?? '')
  || a.title.localeCompare(b.title));
export const findWork = slug => works.find(work => work.slug === slug);
