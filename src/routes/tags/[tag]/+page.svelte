<script>
  import WorkList from '#lib/components/WorkList.svelte';

  let { data } = $props();
</script>

<svelte:head>
  <title>{data.label} — Bill Hart</title>
</svelte:head>

<WorkList works={data.works} title={data.label} intro={data.intro} />
