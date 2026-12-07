/**
 * Contrato mínimo de audiências de cliente.
 * Nenhuma regra de autorização é executada no frontend: a API Python é a única autoridade.
 */
export type NiceCarAudience =
  | "nicecar:public"
  | "nicecar:consumer"
  | "nicecar:provider"
  | "nicecar:internal";

export interface SurfaceClientConfig {
  audience: NiceCarAudience;
  apiBaseUrl: string;
}

export function buildAudienceHeaders(
  audience: NiceCarAudience,
): Record<string, string> {
  return {
    "X-NiceCar-Audience": audience,
  };
}
