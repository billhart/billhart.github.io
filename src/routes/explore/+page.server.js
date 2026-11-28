import { works } from '#lib/server/content.js';
import { graph } from '#lib/server/graph.js';

export function load() {
  return {
    graph,
    works: works.map(({ slug, title, summary, archiveYearTags, tags, previewImage }) => ({
      slug, title, summary, years: archiveYearTags.map(Number), tags, previewImage
    }))
  };
}
