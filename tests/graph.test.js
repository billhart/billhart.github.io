import test from 'node:test';
import assert from 'node:assert/strict';
import { buildGraph, tagSlug } from '../src/lib/tags.js';
test('counts each tag once per work and co-occurrences once per pair', () => {
  const graph = buildGraph([{ tags: ['Sound','sound','Art'] }, { tags: ['sound','art'] }, { tags: ['Isolated'] }]);
  assert.equal(graph.nodes.find(n=>n.id==='sound').count,2);
  assert.deepEqual(graph.links,[{source:'art',target:'sound',weight:2}]);
  assert.equal(graph.nodes.find(n=>n.id==='isolated').count,1);
});
test('tag routes handle punctuation and accents consistently', () => {
  assert.equal(tagSlug('Écriture / art & science'), 'ecriture-art-science');
  assert.deepEqual(buildGraph([]),{nodes:[],links:[]});
});
