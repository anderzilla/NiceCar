import type { ReactNode } from "react";
import { colors } from "@nicecar/design-tokens";

export const metadata = {
  title: "Nice Car — Painel do Prestador (Scaffold)",
  description:
    "Painel web operacional do prestador automotivo (scaffold de preparação).",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="pt-BR">
      <body
        style={{
          margin: 0,
          fontFamily: "system-ui, sans-serif",
          backgroundColor: colors.surfaceMuted,
          color: colors.textPrimary,
        }}
      >
        {children}
      </body>
    </html>
  );
}
