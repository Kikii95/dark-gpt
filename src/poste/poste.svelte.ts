// État du poste et appels au moteur Tauri (logique reprise telle quelle de l'ancien App.svelte).
import { invoke } from "@tauri-apps/api/core";
import { listen, type UnlistenFn } from "@tauri-apps/api/event";
import type {
  AvailableModel,
  Dependance,
  DownloadProgress,
  HealthReport,
  InstallProgress,
  Prerequisites,
} from "./types";

export class Poste {
  loading = $state(true);
  loadingMessage = $state("Contrôle de l'enceinte…");
  error = $state<string | null>(null);
  prerequisites = $state<Prerequisites | null>(null);
  health = $state<HealthReport | null>(null);
  webuiUrl = $state("https://dark-gpt.local");
  showSetup = $state(true);
  servicesRunning = $state(false);
  availableModels = $state<AvailableModel[]>([]);
  selectedModel = $state("dolphin-llama3:8b");
  downloadingModel = $state(false);
  downloadProgress = $state<DownloadProgress | null>(null);
  installingDependency = $state<string | null>(null);
  installProgress = $state<InstallProgress | null>(null);

  private unlistenProgress: UnlistenFn | null = null;
  private unlistenInstall: UnlistenFn | null = null;

  async demarrer() {
    try {
      this.unlistenProgress = await listen<DownloadProgress>(
        "model-download-progress",
        (event) => {
          this.downloadProgress = event.payload;
        },
      );
      this.unlistenInstall = await listen<InstallProgress>(
        "install-progress",
        (event) => {
          this.installProgress = event.payload;
        },
      );
      this.availableModels = await invoke<AvailableModel[]>(
        "get_available_models",
      );
      this.prerequisites = await invoke<Prerequisites>("detect_prerequisites");
      if (
        this.prerequisites.docker.running &&
        this.prerequisites.ollama.running
      ) {
        this.loadingMessage = "Contrôle des services…";
        this.health = await invoke<HealthReport>("check_all_services");
        this.webuiUrl = await invoke<string>("get_webui_url");
        if (this.health.webui.status === "Healthy") {
          this.showSetup = false;
          this.servicesRunning = true;
        }
      }
    } catch (e) {
      this.error = String(e);
    } finally {
      this.loading = false;
    }
  }

  arreter() {
    if (this.unlistenProgress) this.unlistenProgress();
    if (this.unlistenInstall) this.unlistenInstall();
  }

  async refreshPrerequisites() {
    this.loading = true;
    this.loadingMessage = "Nouveau contrôle…";
    this.error = null;
    try {
      this.prerequisites = await invoke<Prerequisites>("detect_prerequisites");
    } catch (e) {
      this.error = String(e);
    } finally {
      this.loading = false;
    }
  }

  async downloadModel(modelName?: string) {
    const model = modelName || this.selectedModel;
    if (!this.prerequisites?.ollama.running) {
      this.error = "Ollama doit être démarré pour prélever un modèle.";
      return;
    }
    this.downloadingModel = true;
    this.downloadProgress = {
      status: `Prélèvement de ${model}…`,
      completed: 0,
      total: 0,
      percent: 0,
    };
    this.error = null;
    try {
      await invoke("pull_model", { modelName: model });
      this.prerequisites = await invoke<Prerequisites>("detect_prerequisites");
    } catch (e) {
      this.error = String(e);
    } finally {
      this.downloadingModel = false;
      this.downloadProgress = null;
    }
  }

  async startServices() {
    this.loading = true;
    this.loadingMessage = "Mise sous confinement…";
    this.error = null;
    try {
      await invoke("start_services");
      this.loadingMessage = "Attente des services…";
      await new Promise((r) => setTimeout(r, 5000));
      this.health = await invoke<HealthReport>("check_all_services");
      this.webuiUrl = await invoke<string>("get_webui_url");
      this.showSetup = false;
      this.servicesRunning = true;
    } catch (e) {
      this.error = String(e);
    } finally {
      this.loading = false;
    }
  }

  async stopServices() {
    this.loading = true;
    this.loadingMessage = "Arrêt des services…";
    try {
      await invoke("stop_services");
      this.servicesRunning = false;
      this.showSetup = true;
    } catch (e) {
      this.error = String(e);
    } finally {
      this.loading = false;
    }
  }

  async installDependency(dep: Dependance) {
    this.installingDependency = dep;
    this.installProgress = null;
    this.error = null;
    try {
      await invoke(dep === "ollama" ? "install_ollama" : "install_docker");
      await this.refreshPrerequisites();
    } catch (e) {
      this.error = String(e);
    } finally {
      this.installingDependency = null;
      this.installProgress = null;
    }
  }
}
