<script lang="ts">
  // Manomètre de dépression : l'aiguille monte d'une graduation par condition remplie ; zone verte = confiné.
  let {
    valeur = 0,
    max = 4,
    libelle = 'Contrôles',
    taille = 150,
    balaye = false,
  }: { valeur?: number; max?: number; libelle?: string; taille?: number; balaye?: boolean } = $props();

  const A0 = -125;
  const A1 = 125;
  const angle = (v: number) => A0 + ((A1 - A0) * Math.min(Math.max(v, 0), max)) / max;
  const polaire = (a: number, r: number) => {
    const t = ((a - 90) * Math.PI) / 180;
    return `${50 + r * Math.cos(t)} ${50 + r * Math.sin(t)}`;
  };
  const arc = (a: number, b: number, r: number) =>
    `M${polaire(a, r)} A${r} ${r} 0 ${b - a > 180 ? 1 : 0} 1 ${polaire(b, r)}`;
  let graduations = $derived(Array.from({ length: max + 1 }, (_, i) => i));
  let fines = $derived(Array.from({ length: max * 4 + 1 }, (_, i) => i / 4));
  let rotation = $derived(angle(valeur));
</script>

<figure class="manometre" style:width="{taille}px">
  <svg viewBox="0 0 100 100" role="img" aria-label="{libelle} : {valeur} sur {max}">
    <defs>
      <radialGradient id="mano-bague" cx="35%" cy="30%">
        <stop offset="0" stop-color="#f4f6f6" />
        <stop offset=".6" stop-color="#a8b0b2" />
        <stop offset="1" stop-color="#4b5356" />
      </radialGradient>
    </defs>
    <circle cx="50" cy="50" r="49" fill="url(#mano-bague)" />
    <circle cx="50" cy="50" r="44" fill="#f3f3ee" stroke="#2b3134" stroke-width="1" />
    <path d={arc(angle(0), angle(max * 0.5), 36)} stroke="#D3231C" stroke-width="5" fill="none" />
    <path d={arc(angle(max * 0.5), angle(max * 0.85), 36)} stroke="#F2C200" stroke-width="5" fill="none" />
    <path d={arc(angle(max * 0.85), angle(max), 36)} stroke="#1E9E5A" stroke-width="5" fill="none" />
    {#each fines as f}
      <path
        d="M{polaire(angle(f), 33)} L{polaire(angle(f), Number.isInteger(f) ? 26 : 30)}"
        stroke="#1b2226"
        stroke-width={Number.isInteger(f) ? 1.6 : 0.7}
      />
    {/each}
    {#each graduations as g}
      {@const p = polaire(angle(g), 21).split(' ')}
      <text x={p[0]} y={Number(p[1]) + 3} class="mano-chiffre">{g}</text>
    {/each}
    <text x="50" y="83" class="mano-unite">{libelle}</text>
    <g class="mano-aiguille" class:balaye style:--angle="{rotation}deg">
      <path d="M50 54 L48.6 50 L50 13 L51.4 50Z" fill="#c21d16" />
    </g>
    <circle cx="50" cy="50" r="5" fill="#1b2226" />
    <circle cx="48.5" cy="48.5" r="1.5" fill="#8d9597" />
    <path d="M14 30 A44 44 0 0 1 60 7" stroke="rgba(255,255,255,.55)" stroke-width="4" fill="none" stroke-linecap="round" />
  </svg>
</figure>

<style>
  .manometre {
    margin: 0;
    flex-shrink: 0;
    filter: drop-shadow(0 6px 10px rgba(0, 0, 0, 0.45));
  }
  svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .mano-chiffre {
    font: 600 8px var(--police-etiquette);
    fill: #1b2226;
    text-anchor: middle;
  }
  .mano-unite {
    font: 700 7px var(--police-plaque);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    fill: #4d5a5f;
    text-anchor: middle;
  }
  .mano-aiguille {
    transform-origin: 50px 50px;
    transform: rotate(var(--angle));
    animation:
      aiguille-monte 1.2s var(--courbe-aiguille) both,
      aiguille-tremble 140ms 1.2s ease-in-out infinite alternate;
  }
  .mano-aiguille.balaye {
    animation: aiguille-balaye 2.4s ease-in-out infinite alternate;
  }
</style>
