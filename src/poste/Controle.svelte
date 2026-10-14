<script lang="ts">
  // L'écran de contrôle : toute la façade de la boîte à gants. La fiche est collée sur l'inox, la vitre montre
  // les spécimens, le pupitre du bas porte la commande ; les portes du sas s'écartent à l'arrivée.
  import Chambre from './Chambre.svelte';
  import FicheControle from './FicheControle.svelte';
  import Plaque from './Plaque.svelte';
  import Pupitre from './Pupitre.svelte';
  import type { Poste } from './poste.svelte';
  let { poste }: { poste: Poste } = $props();
  let specimenPresent = $derived(
    !!poste.prerequisites?.installed_models?.some((m) => m.startsWith(poste.selectedModel)),
  );
</script>

<div class="controle salle">
  <div class="controle-cadre">
    <Plaque mention="Poste de confinement n° 1 · réseau coupé">
      <span class="dymo">Protocole académique</span>
    </Plaque>
    {#if poste.prerequisites}
      <section class="facade inox vis">
        <div class="facade-haut">
          <FicheControle {poste} {specimenPresent} />
          <Chambre {poste} {specimenPresent} />
        </div>
        <div class="ruban" aria-hidden="true"></div>
        <Pupitre {poste} {specimenPresent} />
      </section>
    {/if}
  </div>
  <div class="ouverture" aria-hidden="true">
    <span class="ouverture-porte gauche inox"></span>
    <span class="ouverture-porte droite inox"></span>
  </div>
</div>
