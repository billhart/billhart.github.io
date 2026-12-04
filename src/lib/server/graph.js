import { works } from './content.js';
import legacyAliases from './legacy-aliases.json';
import { buildGraph, isYearTag, tagAliases } from '../tags.js';

export const graph = buildGraph(works);

// Keep the historical year collections available at their existing URLs.
export const yearArchives = new Map(Object.values(legacyAliases)
  .filter(path => path.startsWith('tags/') && isYearTag(path.slice(5)))
  .map(path => [path.slice(5), []]));
for (const work of works) {
  for (const year of work.archiveYearTags) {
    if (!yearArchives.has(year)) yearArchives.set(year, []);
    yearArchives.get(year).push(work);
  }
}

export const tagRedirects = new Map([['null', '/explore/']]);
const topics = new Set(graph.nodes.map(tag => tag.id));
if (!topics.has('sargasso')) {
  tagRedirects.set('sargasso', '/beneath-the-sargasso-sea-exhibition-cast-2011/');
}
for (const [alias, canonical] of tagAliases) {
  if (topics.has(canonical)) tagRedirects.set(alias, '/tags/' + canonical + '/');
}

export const tagPageIds = new Set([...topics, ...yearArchives.keys(), ...tagRedirects.keys()]);
