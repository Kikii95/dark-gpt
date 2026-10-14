<script lang="ts">
  // L'écran de contrôle : la fiche à gauche, le caisson à droite ; les portes du sas s'écartent à l'arrivée.
  import Caisson from './Caisson.svelte';
  import FicheControle from './FicheControle.svelte';
  import Plaque from './Plaque.svelte';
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
      <div class="controle-grille">
        <FicheControle {poste} {specimenPresent} />
        <Caisson {poste} {specimenPresent} />
      </div>
    {/if}
  </div>
  <div class="ouverture" aria-hidden="true">
    <span class="ouverture-porte gauche inox"></span>
    <span class="ouverture-porte droite inox"></span>
  </div>
</div>
