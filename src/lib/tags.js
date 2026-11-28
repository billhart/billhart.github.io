export function tagSlug(value) {
  return value.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'untitled';
}

export const tagAliases = new Map([
  ['generative-art', 'generative'],
  ['submisson', 'submission']
]);

export const isYearTag = value => /^(?:18|19|20|21)\d{2}$/.test(String(value).trim());

export function topicTags(tags) {
  const labels = new Map();
  for (const value of tags) {
    if (typeof value !== 'string') continue;
    const label = value.trim();
    if (!label || label.toLowerCase() === 'null' || isYearTag(label)) continue;

    const slug = tagSlug(label);
    const canonical = tagAliases.get(slug);
    const id = canonical ?? slug;
    if (!labels.has(id)) labels.set(id, canonical ?? label);
  }
  return [...labels.values()];
}

export function buildGraph(works) {
  const nodes = new Map(), links = new Map();
  for (const work of works) {
    const tags = [...new Set((work.tags || []).map(tagSlug))].sort();
    for (const tag of work.tags || []) {
      const id = tagSlug(tag);
      if (!nodes.has(id)) nodes.set(id, { id, label: tag, count: 0 });
    }
    for (const id of tags) nodes.get(id).count++;
    for (let i = 0; i < tags.length; i++) for (let j = i + 1; j < tags.length; j++) {
      const key = tags[i] + '|' + tags[j];
      if (!links.has(key)) links.set(key, { source: tags[i], target: tags[j], weight: 0 });
      links.get(key).weight++;
    }
  }
  return { nodes: [...nodes.values()].sort((a,b) => b.count-a.count || a.label.localeCompare(b.label)), links: [...links.values()] };
}
