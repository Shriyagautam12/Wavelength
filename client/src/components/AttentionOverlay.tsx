// Live readout of the local detection state shown to the student —
// transparency is part of the privacy story: students see exactly
// what signal is being computed about them.

import type { AttentionState } from "../hooks/useAttentionTracker";

const COLORS: Record<AttentionState, string> = {
  ATTENTIVE: "#2f9e6e",
  DISTRACTED: "#e8973a",
  DROWSY: "#d64545",
  ABSENT: "#8a8a8a",
};

export function AttentionOverlay(props: {
  state: AttentionState;
  ear: number;
  gazeRatio: number;
}) {
  const { state, ear, gazeRatio } = props;
  return (
    <div
      style={{
        marginTop: 12,
        padding: "10px 14px",
        borderRadius: 8,
        background: COLORS[state],
        color: "white",
        display: "flex",
        gap: 16,
        alignItems: "baseline",
      }}
    >
      <strong style={{ fontSize: 18 }}>{state}</strong>
      <span>EAR {ear.toFixed(2)}</span>
      <span>gaze {gazeRatio >= 0 ? "+" : ""}{gazeRatio.toFixed(2)}</span>
    </div>
  );
}
