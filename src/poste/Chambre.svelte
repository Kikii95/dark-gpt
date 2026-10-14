<script lang="ts">
  // La chambre vitrée : le portoir des spécimens derrière la vitre, et le prélèvement d'un spécimen absent.
  import Flacons from './Flacons.svelte';
  import Jauge from './Jauge.svelte';
  import Pictogramme from './Pictogramme.svelte';
  import { formatBytes } from './types';
  import type { Poste } from './poste.svelte';
  let { poste, specimenPresent }: { poste: Poste; specimenPresent: boolean } = $props();
  let pre = $derived(poste.prerequisites!);
  let dl = $derived(poste.downloadProgress);
</script>

<div class="chambre-bloc">
  <header class="caisson-entete">
    <Pictogramme genre="danger" taille={44} titre="Danger : spécimen non aligné" />
    <div>
      <h2 class="grave caisson-titre">Chambre des spécimens</h2>
      <p class="caisson-sous">Modèles non alignés. Un seul sort du portoir à la fois.</p>
    </div>
  </header>

  <div class="chambre">
    <Flacons
      modeles={poste.availableModels}
      bind:choisi={poste.selectedModel}
      presents={pre.installed_models}
      bloque={poste.downloadingModel || !!poste.installingDependency}
    />
    <span class="chambre-reflet" aria-hidden="true"></span>
    <span class="chambre-flux" aria-hidden="true"></span>
  </div>

  {#if poste.downloadingModel && dl}
    <div class="prelevement">
      <Jauge
        percent={dl.percent}
        gauche={dl.status}
        droite="{dl.percent.toFixed(1)}&nbsp;%"
        detail="{formatBytes(dl.completed)} / {formatBytes(dl.total)}"
      />
    </div>
  {:else if !specimenPresent}
    <div class="prelevement">
      {#if pre.ollama.running}
        <span class="prelevement-texte">{poste.selectedModel} n'est pas en réserve.</span>
        <button class="bouton obligation" type="button" onclick={() => poste.downloadModel()}>
          <Pictogramme genre="obligation" taille={22} /> Prélever
        </button>
      {:else}
        <span class="prelevement-texte">
          {poste.selectedModel} n'est pas en réserve : prélèvement possible une fois le moteur en marche.
        </span>
      {/if}
    </div>
  {/if}
</div>
