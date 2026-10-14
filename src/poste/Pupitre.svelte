<script lang="ts">
  // Le pupitre du bas de la boîte à gants : les ports à gants encadrent le manomètre et la commande de confinement.
  import Manometre from './Manometre.svelte';
  import Pictogramme from './Pictogramme.svelte';
  import type { Poste } from './poste.svelte';
  let { poste, specimenPresent }: { poste: Poste; specimenPresent: boolean } = $props();
  let pre = $derived(poste.prerequisites!);
  let pret = $derived(pre.docker.running && pre.ollama.running);
  let conditions = $derived(1 + Number(pre.docker.running) + Number(pre.ollama.running) + Number(specimenPresent));
</script>

<div class="pupitre-bas">
  <span class="port grand" aria-hidden="true"></span>
  <div class="commande">
    <Manometre valeur={conditions} max={4} libelle="Contrôles" taille={124} />
    <div class="commande-action">
      {#if pret}
        <span class="commande-socle">
          <button
            class="bouton obligation majeur"
            type="button"
            onclick={() => poste.startServices()}
            disabled={poste.downloadingModel || !!poste.installingDependency}
          >
            <Pictogramme genre="obligation" taille={30} />
            Mettre sous confinement
          </button>
        </span>
        {#if poste.downloadingModel || poste.installingDependency}
          <p class="commande-attente">
            Attendre la fin {poste.downloadingModel ? 'du prélèvement' : "de l'installation"}.
          </p>
        {:else}
        <p class="confinement-note">
          {#if conditions === 4}<Pictogramme genre="surete" taille={22} titre="Conditions remplies" />{/if}
          {pre.model_dolphin
            ? 'Démarre Open-WebUI derrière la vitre, réseau coupé.'
            : 'Le spécimen sera prélevé automatiquement au premier usage.'}
        </p>
        {/if}
      {:else}
        <p class="confinement-bloque">
          <Pictogramme genre="danger" taille={30} />
          Installer et démarrer Docker et Ollama (lignes 2 et 3 de la fiche) pour ouvrir le caisson.
        </p>
      {/if}
    </div>
  </div>
  <span class="port grand" aria-hidden="true"></span>
</div>
