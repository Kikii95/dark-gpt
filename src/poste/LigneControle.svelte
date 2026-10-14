<script lang="ts">
  // Une ligne de la fiche de contrôle : numéro, case cochée au feutre, intitulé, état sur étiquette, action.
  import type { Snippet } from 'svelte';
  type Etat = 'ok' | 'attente' | 'manque' | 'encours';
  let {
    numero,
    intitule,
    objet,
    etat,
    valeur,
    rang = 0,
    action,
    suite,
  }: {
    numero: number;
    intitule: string;
    objet: string;
    etat: Etat;
    valeur: string;
    rang?: number;
    action?: Snippet;
    suite?: Snippet;
  } = $props();
  const couleur: Record<Etat, string> = { ok: 'vert', attente: 'jaune', manque: 'rouge', encours: 'jaune' };
</script>

<li class="ligne" style:--rang={rang}>
  <span class="ligne-numero">{numero}</span>
  <span class="case" class:cochee={etat === 'ok'} aria-hidden="true">
    {#if etat === 'ok'}
      <svg viewBox="0 0 32 32"><path class="coche" d="M5 17c3 2 5 5 7 9 4-9 9-16 16-22" /></svg>
    {:else if etat === 'manque'}
      <svg viewBox="0 0 32 32"><path class="croix" d="M8 8l16 16M24 8 8 24" /></svg>
    {/if}
  </span>
  <span class="ligne-texte">
    <span class="ligne-intitule">{intitule}</span>
    <span class="ligne-objet">{objet}</span>
  </span>
  <span class="ligne-etat">
    {#if action}
      {@render action()}
    {:else}
      <span class="dymo {couleur[etat]}">{valeur}</span>
    {/if}
  </span>
  {#if suite}
    <div class="ligne-suite">{@render suite()}</div>
  {/if}
</li>
