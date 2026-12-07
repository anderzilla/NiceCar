export type ApiSurface = "public" | "consumer" | "provider" | "internal";

export interface HealthResponse {
  status: "ok";
  service: string;
  version: string;
  environment: string;
}

export interface SurfaceStatusResponse {
  surface: ApiSurface;
  ready: boolean;
  note: string;
}

export const API_CONTRACT_VERSION = "0.1.0";
