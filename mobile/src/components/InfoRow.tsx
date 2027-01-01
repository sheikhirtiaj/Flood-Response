import { StyleSheet, Text, View } from "react-native";

import { colors } from "../theme/colors";

type InfoRowProps = {
  label: string;
  value: string;
  detail?: string;
};

export function InfoRow({ label, value, detail }: InfoRowProps) {
  return (
    <View style={styles.row}>
      <View style={styles.copy}>
        <Text style={styles.label}>{label}</Text>
        {detail ? <Text style={styles.detail}>{detail}</Text> : null}
      </View>
      <Text style={styles.value}>{value}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  row: {
    minHeight: 48,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    paddingVertical: 10,
    borderBottomWidth: StyleSheet.hairlineWidth,
    borderBottomColor: colors.border,
  },
  copy: { flex: 1, paddingRight: 12 },
  label: { color: colors.ink, fontSize: 14, fontWeight: "600" },
  detail: { color: colors.muted, fontSize: 12, marginTop: 3 },
  value: { color: colors.muted, fontSize: 12, fontWeight: "700" },
});
