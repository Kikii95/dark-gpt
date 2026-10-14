<script lang="ts">
  // Ligne de la fiche pour Docker ou Ollama : présent, à démarrer, absent (bouton Installer) ou en installation.
  import LigneControle from './LigneControle.svelte';
  import Jauge from './Jauge.svelte';
  import { formatBytes, type Dependance } from './types';
  import type { Poste } from './poste.svelte';
  let {
    poste,
    dep,
    numero,
    intitule,
    objet,
  }: { poste: Poste; dep: Dependance; numero: number; intitule: string; objet: string } = $props();

  let info = $derived(poste.prerequisites![dep]);
  let enCours = $derived(poste.installingDependency === dep);
  let p = $derived(poste.installProgress);
  let mesure = $derived(p && p.phase === 'downloading' && p.total > 0);
  let etat = $derived(info.running ? 'ok' : info.installed ? 'attente' : enCours ? 'encours' : 'manque') as
    | 'ok'
    | 'attente'
    | 'encours'
    | 'manque';
  const PHASES: Record<string, string> = {
    downloading: 'Téléchargement',
    installing: 'Installation',
    verifying: 'Vérification',
    done: 'Terminé',
    error: 'Échec',
  };
  let valeur = $derived(
    info.running ? `v${info.version}` : info.installed ? 'À démarrer' : enCours ? 'Installation…' : 'Absent',
  );
</script>

<LigneControle {numero} {intitule} {objet} {etat} {valeur} rang={numero}>
  {#snippet action()}
    {#if etat === 'manque'}
      <button
        class="bouton obligation"
        type="button"
        onclick={() => poste.installDependency(dep)}
        disabled={!!poste.installingDependency || poste.downloadingModel}
      >
        Installer
      </button>
    {:else}
      <span class="dymo {etat === 'ok' ? 'vert' : 'jaune'}">{valeur}</span>
    {/if}
  {/snippet}
  {#snippet suite()}
    {#if enCours && p}
      <Jauge
        percent={mesure ? p.percent : null}
        gauche="{PHASES[p.phase] ?? p.phase} de {dep === 'ollama' ? 'Ollama' : 'Docker'}"
        droite={mesure ? `${p.percent.toFixed(1)} %` : ''}
        detail={mesure ? `${formatBytes(p.downloaded)} / ${formatBytes(p.total)}` : p.message}
      />
    {/if}
  {/snippet}
</LigneControle>
