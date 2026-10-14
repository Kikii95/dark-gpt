<script lang="ts">
  // Champignon rouge sur socle jaune : arrête les services du poste.
  let { onclick, libelle = "Arrêt d'urgence" }: { onclick: () => void; libelle?: string } = $props();
</script>

<button class="arret-urgence" type="button" aria-label={libelle} {onclick}>
  <span class="arret-socle"><span class="arret-champignon"></span></span>
  <span class="arret-libelle">{libelle}</span>
</button>
