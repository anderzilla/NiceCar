import { API_CONTRACT_VERSION } from "@nicecar/api-contracts";
import type { NiceCarAudience } from "@nicecar/auth-client";
import { colors, radii, spacing } from "@nicecar/design-tokens";
import { buildApiUrl } from "@nicecar/shared-utils";

const AUDIENCE: NiceCarAudience = "nicecar:public";
const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function SitePrestadorScaffoldPage() {
  return (
    <main style={{ maxWidth: 720, margin: "48px auto", padding: spacing.lg }}>
      <section
        style={{
          backgroundColor: colors.surface,
          border: `1px solid ${colors.border}`,
          borderRadius: radii.md,
          padding: spacing.lg,
        }}
      >
        <h1 style={{ marginTop: 0 }}>
          Nice Car — Site Comercial B2B (Prestadores)
        </h1>
        <p style={{ color: colors.textMuted }}>
          Scaffold técnico preparado. Nenhuma funcionalidade comercial ou regra
          de negócio foi implementada nesta etapa.
        </p>
        <ul>
          <li>Audiência: {AUDIENCE}</li>
          <li>Contrato API: v{API_CONTRACT_VERSION}</li>
          <li>
            Health endpoint: {buildApiUrl(API_BASE, "/api/v1/public/status")}
          </li>
        </ul>
      </section>
    </main>
  );
}
