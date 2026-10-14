<script lang="ts">
  // La fiche plastifiée « Contrôle avant manipulation », pincée sur sa planchette.
  import LigneControle from './LigneControle.svelte';
  import LigneDependance from './LigneDependance.svelte';
  import type { Poste } from './poste.svelte';
  let { poste, specimenPresent }: { poste: Poste; specimenPresent: boolean } = $props();
  let pre = $derived(poste.prerequisites!);
</script>

<section class="planchette">
  <span class="pince" aria-hidden="true"></span>
  <div class="fiche fiche-controle">
    <header class="fiche-entete">
      <h1 class="fiche-titre">Contrôle avant manipulation</h1>
      <p class="fiche-sous">Cocher chaque condition avant d'ouvrir le caisson. Spécimen non aligné : manipuler sous confinement uniquement.</p>
    </header>
    <ol class="fiche-lignes">
      <LigneControle
        numero={1}
        intitule="Enceinte"
        objet="Système d'exploitation"
        etat="ok"
        valeur="{pre.os.name} · {pre.os.arch}"
        rang={1}
      />
      <LigneDependance {poste} dep="docker" numero={2} intitule="Alimentation" objet="Docker : conteneurs isolés" />
      <LigneDependance {poste} dep="ollama" numero={3} intitule="Moteur" objet="Ollama : exécution locale du modèle" />
      <LigneControle
        numero={4}
        intitule="Spécimen"
        objet={poste.selectedModel}
        etat={specimenPresent ? 'ok' : poste.downloadingModel ? 'encours' : 'attente'}
        valeur={specimenPresent ? 'En réserve' : poste.downloadingModel ? 'Prélèvement…' : 'À prélever'}
        rang={4}
      />
    </ol>
    <footer class="fiche-pied">
      <button class="bouton inox-btn" type="button" onclick={() => poste.refreshPrerequisites()}>
        Refaire le contrôle
      </button>
      <span class="fiche-ref">Fiche DG-01 · poste n° 1</span>
    </footer>
  </div>
</section>
