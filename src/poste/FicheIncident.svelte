<script lang="ts">
  // Fiche d'incident : ce qui a échoué, en clair, et les deux suites possibles.
  import Pictogramme from './Pictogramme.svelte';
  let { message, onclasser }: { message: string; onclasser: () => void } = $props();
</script>

<div class="incident salle">
  <span class="gyrophare rouge" aria-hidden="true"></span>
  <article class="fiche fiche-incident" role="alert">
    <div class="ruban ruban-incident" aria-hidden="true"></div>
    <header class="incident-bandeau">
      <Pictogramme genre="arret" taille={40} />
      <h1 class="incident-titre">Fiche d'incident</h1>
      <span class="incident-ref">DG-INC</span>
    </header>
    <dl class="incident-champs">
      <dt>Poste</dt>
      <dd>Dark-GPT · confinement n° 1</dd>
      <dt>Nature de l'incident</dt>
      <dd class="incident-message">{message}</dd>
      <dt>Conduite à tenir</dt>
      <dd>Corriger la cause indiquée ci-dessus, puis recommencer le contrôle. Le spécimen reste confiné.</dd>
    </dl>
    <footer class="incident-actions">
      <button class="bouton inox-btn" type="button" onclick={onclasser}>Classer</button>
      <button class="bouton obligation" type="button" onclick={() => window.location.reload()}>Recommencer</button>
    </footer>
  </article>
</div>
