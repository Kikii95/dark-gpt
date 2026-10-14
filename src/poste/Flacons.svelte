<script lang="ts">
  // Le portoir des spécimens : un flacon étiqueté par modèle, on en sort un pour le manipuler.
  import type { AvailableModel } from './types';
  let {
    modeles,
    choisi = $bindable(),
    presents,
    bloque = false,
  }: { modeles: AvailableModel[]; choisi: string; presents: string[]; bloque?: boolean } = $props();
  const present = (nom: string) => presents?.some((m) => m.startsWith(nom));
</script>

<fieldset class="portoir" disabled={bloque}>
  <legend class="sr">Choisir le spécimen</legend>
  {#each modeles as m (m.name)}
    <label class="flacon" class:choisi={choisi === m.name}>
      <input type="radio" name="specimen" value={m.name} bind:group={choisi} />
      <span class="flacon-verre" aria-hidden="true">
        <span class="flacon-bouchon"></span>
        <span class="flacon-liquide" style:--niveau="{m.recommended ? 62 : 48}%"></span>
      </span>
      <span class="flacon-etiquette">
        <span class="flacon-nom">{m.name}</span>
        <span class="flacon-mesures">{m.size} · {m.ram_required} RAM</span>
        <span class="flacon-mentions">
          {#if m.recommended}<span class="tampon">Recommandé</span>{/if}
          {#if present(m.name)}<span class="dymo vert">En réserve</span>{/if}
        </span>
      </span>
    </label>
  {/each}
</fieldset>
