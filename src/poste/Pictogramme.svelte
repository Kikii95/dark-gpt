<script lang="ts">
  // Panneaux ISO 7010 dessinés pour le poste : jaune = danger, bleu = obligation, vert = sûr, rouge = arrêt.
  type Genre = 'danger' | 'obligation' | 'surete' | 'arret';
  let { genre, taille = 40, titre = '' }: { genre: Genre; taille?: number; titre?: string } = $props();
</script>

<svg
  class="picto"
  width={taille}
  height={taille}
  viewBox="0 0 48 48"
  role={titre ? 'img' : undefined}
  aria-label={titre || undefined}
  aria-hidden={titre ? undefined : 'true'}
>
  {#if genre === 'danger'}
    <path d="M24 3 46 43H2Z" fill="#F2C200" stroke="#151515" stroke-width="3.2" stroke-linejoin="round" />
    <path d="M13 20h22v12H23l-5 5v-5h-5Z" fill="#151515" />
    <path d="m26 21-5 6h4l-3 5 7-7h-4l3-4Z" fill="#F2C200" />
  {:else if genre === 'obligation'}
    <circle cx="24" cy="24" r="22" fill="#1F5FAD" stroke="#fff" stroke-width="1.5" />
    <path d="M24 9v20m-8-8 8 8 8-8" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" />
    <path d="M12 33v5h24v-5" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
  {:else if genre === 'surete'}
    <rect x="2" y="2" width="44" height="44" rx="3" fill="#1E9E5A" stroke="#fff" stroke-width="1.5" />
    <path d="m12 25 8 8 16-17" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" />
  {:else}
    <circle cx="24" cy="24" r="22" fill="#D3231C" stroke="#fff" stroke-width="1.5" />
    <rect x="11" y="20" width="26" height="8" rx="1.5" fill="#fff" />
  {/if}
</svg>

<style>
  .picto {
    flex-shrink: 0;
    filter: drop-shadow(0 1px 1px rgba(0, 0, 0, 0.45));
  }
</style>
