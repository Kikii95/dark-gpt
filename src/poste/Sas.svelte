<script lang="ts">
  // Le sas pendant un contrôle : deux portes fermées, hublot central, aiguille qui cherche sa pression.
  import Manometre from './Manometre.svelte';
  let { message }: { message: string } = $props();
</script>

<div class="sas salle" role="status" aria-live="polite">
  <div class="sas-porte gauche"><span class="sas-pochoir">Sas</span><span class="sas-chant"></span></div>
  <div class="sas-porte droite"><span class="sas-pochoir">N° 1</span><span class="sas-chant"></span></div>
  <div class="sas-centre">
    <div class="sas-hublot">
      <Manometre balaye libelle="Pression" taille={150} />
    </div>
    <p class="sas-message dymo">{message}</p>
  </div>
  <span class="gyrophare" aria-hidden="true"></span>
</div>
