export interface Prerequisites {
  os: { name: string; version: string; arch: string };
  docker: {
    installed: boolean;
    running: boolean;
    version?: string;
    download_url?: string;
  };
  ollama: {
    installed: boolean;
    running: boolean;
    version?: string;
    download_url?: string;
  };
  model_dolphin: boolean;
  installed_models: string[];
  https_configured: boolean;
}

export interface ServiceHealth {
  name: string;
  status: string;
  message?: string;
}

export interface HealthReport {
  docker: ServiceHealth;
  ollama: ServiceHealth;
  webui: ServiceHealth;
  caddy: ServiceHealth;
}

export interface DownloadProgress {
  status: string;
  completed: number;
  total: number;
  percent: number;
}

export interface InstallProgress {
  dependency: string;
  phase: string;
  downloaded: number;
  total: number;
  percent: number;
  message: string;
}

export interface AvailableModel {
  name: string;
  size: string;
  ram_required: string;
  recommended: boolean;
}

export type Dependance = "ollama" | "docker";

export function formatBytes(bytes: number): string {
  if (bytes === 0) return "0 B";
  const k = 1024;
  const sizes = ["B", "KB", "MB", "GB"];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + " " + sizes[i];
}
