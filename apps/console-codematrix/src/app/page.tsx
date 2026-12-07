import { API_CONTRACT_VERSION } from "@nicecar/api-contracts";
import type { NiceCarAudience } from "@nicecar/auth-client";
import { colors, radii, spacing } from "@nicecar/design-tokens";
import { buildApiUrl } from "@nicecar/shared-utils";

const AUDIENCE: NiceCarAudience = "nicecar:internal";
const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function ConsoleCodeMatrixScaffoldPage() {
  return (
    <main style={{ maxWidth: 720, margin: "48px auto", padding: spacing.lg }}>
      <section
        style={{
          backgroundColor: colors.surface,
          border: `2px solid ${colors.internalAccent}`,
          borderRadius: radii.md,
          padding: spacing.lg,
        }}
      >
        <h1 style={{ marginTop: 0 }}>
          CodeMatrix — Console Interno (Acesso Restrito)
        </h1>
        <p style={{ color: colors.textMuted }}>
          Aplicação isolada para governança da plataforma, assinaturas, módulos,
          suporte auditado e operação emergencial Nice Car. Não herda papéis de
          dono de prestador. Nenhuma função de negócio foi implementada nesta
          etapa.
        </p>
        <ul>
          <li>Audiência: {AUDIENCE}</li>
          <li>Contrato API: v{API_CONTRACT_VERSION}</li>
          <li>
            Status endpoint: {buildApiUrl(API_BASE, "/api/v1/internal/status")}
          </li>
        </ul>
      </section>
    </main>
  );
}
