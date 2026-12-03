const isElement = (node, tag) => node.type === 'element' && node.tagName === tag;
const isImage = node => isElement(node, 'img');
const isWhitespace = node => node.type === 'text' && !node.value.trim();
const isImageLink = node => isElement(node, 'a') && node.children.some(isImage)
  && node.children.every(child => isImage(child) || isWhitespace(child));

export default function accessibleImages() {
  return tree => {
    function walk(node) {
      if (isImage(node)) {
        // MDsveX omits alt for empty-alt Markdown images.
        node.properties ||= {};
        node.properties.alt ??= '';
        node.properties.loading ??= 'lazy';
      }
      if (isElement(node, 'p')) {
        const images = node.children.filter(child => !isWhitespace(child) && !isElement(child, 'br'));
        if (images.length && images.every(child => isImage(child) || isImageLink(child))) {
          node.properties ||= {};
          node.properties.className = [...(node.properties.className ?? []), 'work-images'];
          node.children = images;
        }
      }
      node.children?.forEach(walk);
    }
    walk(tree);
  };
}
