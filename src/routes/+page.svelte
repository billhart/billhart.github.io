<script>
  import Content from '../content/works/front-page.md';
  import WorkPage from '#lib/components/WorkPage.svelte';
  let { data } = $props();
</script>
<WorkPage work={data.work} {Content} />
