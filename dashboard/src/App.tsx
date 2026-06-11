import { EngagementGauge } from "./components/EngagementGauge";
import { SessionTimeline } from "./components/SessionTimeline";

// Week 5 TODO: subscribe to ws://localhost:8080/ws/teacher and feed live
// AggregatedStats into both components; placeholder data for now.
export default function App() {
  return (
    <main style={{ fontFamily: "system-ui", padding: 24, maxWidth: 960 }}>
      <h1>Wavelength — Teacher Dashboard</h1>
      <div style={{ display: "flex", gap: 32, flexWrap: "wrap" }}>
        <EngagementGauge attentivePercent={72} />
        <SessionTimeline />
      </div>
    </main>
  );
}
