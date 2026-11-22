const modules = import.meta.glob('/src/content/works/*.md');
export async function load({ data }) {
  const module = await modules[`/src/content/works/${data.work.slug}.md`]();
  return { ...data, Content: module.default };
}
