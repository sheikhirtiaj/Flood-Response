import {
  SafeAreaView,
  ScrollView,
  StatusBar,
  StyleSheet,
  Text,
  View,
} from "react-native";

import { InfoRow } from "../components/InfoRow";
import { QuickActionCard } from "../components/QuickActionCard";
import { colors } from "../theme/colors";

const dataSources = [
  { label: "BWDB · River levels", value: "Not connected" },
  { label: "FFWC · Flood forecasts", value: "Not connected" },
  { label: "BMD · Weather warnings", value: "Not connected" },
];

export function HomeScreen() {
  return (
    <SafeAreaView style={styles.safeArea}>
      <StatusBar barStyle="dark-content" backgroundColor={colors.background} />
      <ScrollView contentContainerStyle={styles.content}>
        <View style={styles.header}>
          <View style={styles.brandMark}>
            <Text style={styles.brandMarkText}>FR</Text>
          </View>
          <View style={styles.headerCopy}>
            <Text style={styles.appName}>Flood-Response</Text>
            <Text style={styles.tagline}>Local information. Safer decisions.</Text>
          </View>
        </View>

        <View style={styles.locationCard}>
          <Text style={styles.eyebrow}>PILOT AREA</Text>
          <Text style={styles.location}>Islampur Upazila</Text>
          <Text style={styles.district}>Jamalpur, Bangladesh</Text>
        </View>

        <View style={styles.demoNotice}>
          <Text style={styles.noticeIcon}>ⓘ</Text>
          <View style={styles.noticeCopy}>
            <Text style={styles.noticeTitle}>Development preview</Text>
            <Text style={styles.noticeText}>
              Live river data, weather feeds and emergency alerts are not connected yet.
            </Text>
          </View>
        </View>

        <View style={styles.sectionHeading}>
          <Text style={styles.sectionTitle}>Flood situation</Text>
          <Text style={styles.sectionMeta}>CURRENT FEED</Text>
        </View>
        <View style={styles.statusCard}>
          <View style={styles.statusTopRow}>
            <View style={styles.statusDot} />
            <Text style={styles.statusLabel}>Awaiting official data</Text>
          </View>
          <Text style={styles.statusDescription}>
            No verified river-level or flood-warning feed is available in this build.
          </Text>
          <View style={styles.statusDivider} />
          <Text style={styles.timestamp}>Last checked: Not available</Text>
        </View>

        <View style={styles.sectionHeading}>
          <Text style={styles.sectionTitle}>Quick actions</Text>
          <Text style={styles.sectionMeta}>COMING NEXT</Text>
        </View>
        <View style={styles.actionGrid}>
          <QuickActionCard
            icon="📍"
            title="Report flooding"
            description="Share a location-based community report."
          />
          <QuickActionCard
            icon="🏠"
            title="Find a shelter"
            description="View verified nearby shelter information."
          />
        </View>
        <View style={[styles.actionGrid, styles.secondActionRow]}>
          <QuickActionCard
            icon="🛣️"
            title="Safe routes"
            description="Check route information when verified."
          />
          <QuickActionCard
            icon="☎️"
            title="Emergency help"
            description="Access trusted emergency contacts."
          />
        </View>

        <View style={styles.sectionHeading}>
          <Text style={styles.sectionTitle}>Official information sources</Text>
        </View>
        <View style={styles.sourcesCard}>
          {dataSources.map((source) => (
            <InfoRow key={source.label} label={source.label} value={source.value} />
          ))}
          <Text style={styles.sourceFootnote}>
            Source connections will be added after feed access and data validation are confirmed.
          </Text>
        </View>

        <Text style={styles.footer}>
          Flood-Response · Day 1 development build · Not for emergency use
        </Text>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safeArea: { flex: 1, backgroundColor: colors.background },
  content: { paddingHorizontal: 20, paddingTop: 12, paddingBottom: 36 },
  header: { flexDirection: "row", alignItems: "center", marginBottom: 22 },
  brandMark: {
    width: 46,
    height: 46,
    borderRadius: 14,
    backgroundColor: colors.navy,
    alignItems: "center",
    justifyContent: "center",
  },
  brandMarkText: { color: "#FFFFFF", fontWeight: "900", fontSize: 15 },
  headerCopy: { marginLeft: 12 },
  appName: { color: colors.navy, fontSize: 20, fontWeight: "800", letterSpacing: -0.4 },
  tagline: { color: colors.muted, fontSize: 12, marginTop: 3 },
  locationCard: {
    backgroundColor: colors.navy,
    borderRadius: 18,
    padding: 20,
    marginBottom: 14,
  },
  eyebrow: { color: "#B9D8F2", fontSize: 10, fontWeight: "800", letterSpacing: 1.4 },
  location: { color: "#FFFFFF", fontSize: 23, fontWeight: "800", marginTop: 7 },
  district: { color: "#D7E7F5", fontSize: 13, marginTop: 4 },
  demoNotice: {
    flexDirection: "row",
    alignItems: "flex-start",
    backgroundColor: colors.warningLight,
    borderColor: "#F1D48A",
    borderWidth: 1,
    borderRadius: 14,
    padding: 13,
    marginBottom: 24,
  },
  noticeIcon: { color: colors.warning, fontSize: 18, fontWeight: "800", marginRight: 10 },
  noticeCopy: { flex: 1 },
  noticeTitle: { color: colors.warning, fontWeight: "800", fontSize: 13 },
  noticeText: { color: "#765400", fontSize: 12, lineHeight: 17, marginTop: 3 },
  sectionHeading: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 10,
  },
  sectionTitle: { color: colors.ink, fontSize: 17, fontWeight: "800", flex: 1 },
  sectionMeta: { color: colors.muted, fontSize: 9, fontWeight: "800", letterSpacing: 0.8 },
  statusCard: {
    backgroundColor: colors.surface,
    borderWidth: 1,
    borderColor: colors.border,
    borderRadius: 16,
    padding: 16,
    marginBottom: 24,
  },
  statusTopRow: { flexDirection: "row", alignItems: "center" },
  statusDot: { width: 9, height: 9, borderRadius: 5, backgroundColor: colors.warning, marginRight: 8 },
  statusLabel: { color: colors.ink, fontWeight: "800", fontSize: 14 },
  statusDescription: { color: colors.muted, fontSize: 12, lineHeight: 18, marginTop: 9 },
  statusDivider: { height: 1, backgroundColor: colors.border, marginVertical: 12 },
  timestamp: { color: colors.muted, fontSize: 11 },
  actionGrid: { flexDirection: "row", gap: 10, marginBottom: 10 },
  secondActionRow: { marginBottom: 24 },
  sourcesCard: {
    backgroundColor: colors.surface,
    borderWidth: 1,
    borderColor: colors.border,
    borderRadius: 16,
    paddingHorizontal: 14,
    paddingTop: 4,
    paddingBottom: 12,
  },
  sourceFootnote: { color: colors.muted, fontSize: 11, lineHeight: 16, marginTop: 10 },
  footer: { color: colors.muted, fontSize: 10, textAlign: "center", marginTop: 24 },
});
