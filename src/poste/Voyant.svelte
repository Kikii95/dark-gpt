<script lang="ts">
  // Voyant de pupitre encastré. vert = sain, jaune = en cours / attention, rouge = panne, éteint = inconnu.
  let { etat = 'eteint', respire = false }: { etat?: 'vert' | 'jaune' | 'rouge' | 'eteint'; respire?: boolean } =
    $props();
</script>

<span class="voyant {etat}" class:respire aria-hidden="true"></span>
