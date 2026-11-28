import { error, redirect } from '@sveltejs/kit';
import { works } from '#lib/server/content.js';
import { graph, tagPageIds, tagRedirects, yearArchives } from '#lib/server/graph.js';
import { tagSlug } from '#lib/tags.js';

export const entries = () => [...tagPageIds].map(tag => ({ tag }));

export function load({ params }) {
  const id = params.tag;
  const destination = tagRedirects.get(id);
  if (destination) redirect(308, destination);

  const archivedWorks = yearArchives.get(id);
  if (archivedWorks) {
    return {
      label: id,
      intro: 'Works filed under this year in the original archive.',
      works: archivedWorks
    };
  }

  const tag = graph.nodes.find(topic => topic.id === id);
  if (!tag) error(404, 'Tag not found');
  return {
    label: tag.label,
    intro: 'Follow an idea through the archive. Explore the tag navigator to find related themes.',
    works: works.filter(work => work.tags.some(label => tagSlug(label) === id))
  };
}
