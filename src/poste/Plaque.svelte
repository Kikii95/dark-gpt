<script lang="ts">
  // Plaque gravée du poste : nom, mention de confinement, commandes à droite.
  import type { Snippet } from 'svelte';
  let { mention, children }: { mention: string; children?: Snippet } = $props();
</script>

<header class="plaque inox vis">
  <div class="plaque-nom">
    <span class="grave plaque-titre">Dark-GPT</span>
    <span class="grave plaque-mention">{mention}</span>
  </div>
  {#if children}
    <div class="plaque-commandes">{@render children()}</div>
  {/if}
</header>

<style>
  .plaque {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px 24px;
    padding: 14px 30px;
  }
  .plaque-nom {
    display: flex;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 4px 16px;
    min-width: 0;
  }
  .plaque-titre {
    font-size: 2rem;
    line-height: 1;
    letter-spacing: 0.1em;
  }
  .plaque-mention {
    font-size: 0.95rem;
    font-weight: 600;
    color: #2a3134;
  }
  .plaque-commandes {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px 18px;
  }
  @media (max-width: 640px) {
    .plaque {
      padding: 12px 22px;
    }
    .plaque-titre {
      font-size: 1.6rem;
    }
  }
</style>
