<script lang="ts">
  // La manipulation : plaque de commande (voyants des services, arrêt d'urgence) au-dessus du hublot.
  import ArretUrgence from './ArretUrgence.svelte';
  import Hublot from './Hublot.svelte';
  import Plaque from './Plaque.svelte';
  import Voyant from './Voyant.svelte';
  import type { Poste } from './poste.svelte';
  let { poste }: { poste: Poste } = $props();

  const etat = (s?: string) => (s === 'Healthy' ? 'vert' : s === 'Unhealthy' ? 'rouge' : 'eteint');
  let services = $derived(
    poste.health
      ? [
          ['Docker', poste.health.docker.status],
          ['Ollama', poste.health.ollama.status],
          ['Open-WebUI', poste.health.webui.status],
          ['Caddy', poste.health.caddy.status],
        ]
      : [],
  );
</script>

<div class="console salle">
  <Plaque mention={poste.servicesRunning ? 'Manipulation en cours · réseau coupé' : 'Caisson ouvert'}>
    <ul class="services" aria-label="État des services">
      {#each services as [nom, statut]}
        <li class="service">
          <Voyant etat={etat(statut)} respire={statut === 'Healthy'} />
          <span class="grave service-nom">{nom}</span>
        </li>
      {/each}
    </ul>
    <a class="bouton inox-btn" href={poste.webuiUrl} target="_blank" rel="noopener noreferrer">
      Ouvrir<span class="ouvrir-long">&nbsp;hors du poste</span> ↗
    </a>
    <ArretUrgence onclick={() => poste.stopServices()} />
  </Plaque>
  <Hublot src={poste.webuiUrl} />
</div>
