import { Alert, Pressable, StyleSheet, Text, View } from "react-native";

import { colors } from "../theme/colors";

type QuickActionCardProps = {
  icon: string;
  title: string;
  description: string;
};

export function QuickActionCard({
  icon,
  title,
  description,
}: QuickActionCardProps) {
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={`${title}. Planned feature.`}
      onPress={() =>
        Alert.alert(title, "This feature is planned for a later development day.")
      }
      style={({ pressed }) => [styles.card, pressed && styles.pressed]}
    >
      <View style={styles.iconWrap}>
        <Text style={styles.icon}>{icon}</Text>
      </View>
      <Text style={styles.title}>{title}</Text>
      <Text style={styles.description}>{description}</Text>
      <Text style={styles.comingSoon}>PLANNED</Text>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  card: {
    flex: 1,
    minHeight: 142,
    backgroundColor: colors.surface,
    borderRadius: 16,
    borderWidth: 1,
    borderColor: colors.border,
    padding: 14,
  },
  pressed: { opacity: 0.78 },
  iconWrap: {
    width: 38,
    height: 38,
    borderRadius: 12,
    backgroundColor: colors.blueLight,
    alignItems: "center",
    justifyContent: "center",
    marginBottom: 10,
  },
  icon: { fontSize: 19 },
  title: { color: colors.ink, fontSize: 14, fontWeight: "700" },
  description: { color: colors.muted, fontSize: 12, lineHeight: 17, marginTop: 4 },
  comingSoon: {
    color: colors.blue,
    fontSize: 9,
    fontWeight: "800",
    letterSpacing: 0.8,
    marginTop: 10,
  },
});
