<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { Poste } from './poste/poste.svelte';
  import Sas from './poste/Sas.svelte';
  import Controle from './poste/Controle.svelte';
  import Console from './poste/Console.svelte';
  import FicheIncident from './poste/FicheIncident.svelte';

  const poste = new Poste();
  onMount(() => poste.demarrer());
  onDestroy(() => poste.arreter());
</script>

<main>
  {#if poste.loading}
    <Sas message={poste.loadingMessage} />
  {:else if poste.error}
    <FicheIncident message={poste.error} onclasser={() => (poste.error = null)} />
  {:else if poste.showSetup}
    <Controle {poste} />
  {:else}
    <Console {poste} />
  {/if}
</main>
