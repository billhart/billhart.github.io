// MDsveX omits alt for empty-alt Markdown images. Keep decorative images accessible.
export default function accessibleImages() {
  return tree => {
    function walk(node) {
      if (node.type === 'element' && node.tagName === 'img') {
        node.properties ||= {};
        node.properties.alt ??= '';
        node.properties.loading ??= 'lazy';
      }
      node.children?.forEach(walk);
    }
    walk(tree);
  };
}
