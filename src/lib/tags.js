export function tagSlug(value) {
  return value.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'untitled';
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
