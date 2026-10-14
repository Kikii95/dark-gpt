<script lang="ts">
  // Avance sur ruban de balisage. percent = null : opération en cours sans mesure (le ruban défile seul).
  let {
    percent = null,
    gauche = '',
    droite = '',
    detail = '',
    sombre = false,
  }: { percent?: number | null; gauche?: string; droite?: string; detail?: string; sombre?: boolean } = $props();
</script>

<div class="bloc-jauge" class:sombre>
  <div
    class="jauge"
    class:indetermine={percent === null}
    role="progressbar"
    aria-valuemin="0"
    aria-valuemax="100"
    aria-valuenow={percent ?? undefined}
    aria-label={gauche}
  >
    <div class="jauge-avance defile" style:width={percent === null ? '100%' : `${percent}%`}></div>
  </div>
  {#if gauche || droite}
    <div class="jauge-legende">
      <span class="tronque">{gauche}</span>
      <span class="jauge-pourcent">{droite}</span>
    </div>
  {/if}
  {#if detail}
    <div class="jauge-detail">{detail}</div>
  {/if}
</div>

<style>
  .bloc-jauge {
    color: var(--encre-douce);
  }
  .bloc-jauge.sombre {
    color: var(--texte-doux);
  }
  .jauge-pourcent {
    font-weight: 600;
    color: var(--encre);
  }
  .sombre .jauge-pourcent {
    color: var(--texte);
  }
  .jauge-detail {
    margin-top: 2px;
    font-family: var(--police-etiquette);
    font-size: 0.74rem;
    opacity: 0.85;
  }
  .tronque {
    min-width: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
</style>
