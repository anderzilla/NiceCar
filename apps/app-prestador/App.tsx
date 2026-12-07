import { API_CONTRACT_VERSION } from "@nicecar/api-contracts";
import type { NiceCarAudience } from "@nicecar/auth-client";
import { colors, spacing } from "@nicecar/design-tokens";
import { buildApiUrl } from "@nicecar/shared-utils";
import { SafeAreaView, StyleSheet, Text, View } from "react-native";

const AUDIENCE: NiceCarAudience = "nicecar:provider";
const API_BASE = "http://localhost:8000";

export default function App() {
  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.card}>
        <Text style={styles.title}>Nice Car — App do Prestador</Text>
        <Text style={styles.body}>
          Scaffold móvel preparado para operação no estabelecimento e
          atendimento em campo autorizado. Nenhuma funcionalidade de negócio foi
          implementada nesta etapa.
        </Text>
        <Text style={styles.meta}>Audiência: {AUDIENCE}</Text>
        <Text style={styles.meta}>Contrato API: v{API_CONTRACT_VERSION}</Text>
        <Text style={styles.meta}>
          Endpoint: {buildApiUrl(API_BASE, "/api/v1/provider/status")}
        </Text>
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.surfaceMuted,
    justifyContent: "center",
    padding: spacing.lg,
  },
  card: {
    backgroundColor: colors.surface,
    padding: spacing.lg,
    borderRadius: 10,
    borderWidth: 1,
    borderColor: colors.border,
  },
  title: {
    fontSize: 20,
    fontWeight: "700",
    color: colors.textPrimary,
    marginBottom: spacing.sm,
  },
  body: {
    fontSize: 14,
    color: colors.textMuted,
    marginBottom: spacing.md,
  },
  meta: {
    fontSize: 12,
    color: colors.textPrimary,
  },
});
