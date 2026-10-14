<script lang="ts">
  // La vitre du caisson : la conversation se manipule derrière, à travers les ports à gants.
  let { src }: { src: string } = $props();
</script>

<section class="hublot inox">
  <div class="hublot-vitre">
    <iframe {src} title="Open-WebUI" allow="clipboard-write; microphone"></iframe>
    <span class="hublot-flux" aria-hidden="true"></span>
    <span class="hublot-reflet" aria-hidden="true"></span>
  </div>
  <div class="hublot-bandeau">
    <span class="port" aria-hidden="true"></span>
    <span class="grave hublot-legende">Manipulation derrière la vitre · réseau coupé</span>
    <span class="port" aria-hidden="true"></span>
  </div>
</section>
