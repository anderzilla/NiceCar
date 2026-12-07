import type { ReactNode } from "react";
import { colors } from "@nicecar/design-tokens";

export const metadata = {
  title: "CodeMatrix — Console Interno Nice Car (Scaffold)",
  description:
    "Console interno separado para administração da plataforma e operação emergencial.",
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
