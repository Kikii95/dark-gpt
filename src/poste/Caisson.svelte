<script lang="ts">
  // Le caisson inox : la chambre vitrée où attendent les spécimens, le manomètre et la mise sous confinement.
  import Flacons from './Flacons.svelte';
  import Jauge from './Jauge.svelte';
  import Manometre from './Manometre.svelte';
  import Pictogramme from './Pictogramme.svelte';
  import { formatBytes } from './types';
  import type { Poste } from './poste.svelte';
  let { poste, specimenPresent }: { poste: Poste; specimenPresent: boolean } = $props();

  let pre = $derived(poste.prerequisites!);
  let pret = $derived(pre.docker.running && pre.ollama.running);
  let conditions = $derived(1 + Number(pre.docker.running) + Number(pre.ollama.running) + Number(specimenPresent));
  let dl = $derived(poste.downloadProgress);
</script>

<section class="caisson inox vis">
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
  </div>

  <div class="prelevement">
    {#if specimenPresent}
      <span class="dymo vert">{poste.selectedModel} · en réserve</span>
    {:else if poste.downloadingModel && dl}
      <Jauge
        percent={dl.percent}
        gauche={dl.status}
        droite="{dl.percent.toFixed(1)} %"
        detail="{formatBytes(dl.completed)} / {formatBytes(dl.total)}"
        sombre={false}
      />
    {:else}
      <span class="prelevement-texte">{poste.selectedModel} n'est pas en réserve.</span>
      <button class="bouton obligation" type="button" onclick={() => poste.downloadModel()} disabled={!pre.ollama.running}>
        <Pictogramme genre="obligation" taille={22} /> Prélever
      </button>
    {/if}
  </div>

  <div class="ruban" aria-hidden="true"></div>

  <div class="confinement">
    <Manometre valeur={conditions} max={4} libelle="Contrôles" taille={140} />
    <div class="confinement-action">
      {#if pret}
        <button
          class="bouton obligation majeur"
          type="button"
          onclick={() => poste.startServices()}
          disabled={poste.downloadingModel || !!poste.installingDependency}
        >
          Mettre sous confinement
        </button>
        <p class="confinement-note">
          {#if conditions === 4}<Pictogramme genre="surete" taille={22} titre="Conditions remplies" />{/if}
          {pre.model_dolphin
            ? 'Démarre Open-WebUI derrière la vitre, réseau coupé.'
            : 'Le spécimen sera prélevé automatiquement au premier usage.'}
        </p>
      {:else}
        <p class="confinement-bloque">
          <Pictogramme genre="danger" taille={30} />
          Installer et démarrer Docker et Ollama pour ouvrir le caisson.
        </p>
      {/if}
    </div>
  </div>
</section>
