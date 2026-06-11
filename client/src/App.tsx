import { useAttentionTracker } from "./hooks/useAttentionTracker";
import { useWebSocket } from "./hooks/useWebSocket";
import { AttentionOverlay } from "./components/AttentionOverlay";
import { useEffect } from "react";

export default function App() {
  const { videoRef, state, ear, gazeRatio, ready } = useAttentionTracker();
  const { send, connected } = useWebSocket("ws://localhost:8080/ws/student");

  // Emit one attention event per second — same schema as the Python prototype.
  useEffect(() => {
    const id = setInterval(() => {
      send({
        timestamp: Math.floor(Date.now() / 1000),
        state,
        ear,
        gaze_ratio: gazeRatio,
      });
    }, 1000);
    return () => clearInterval(id);
  }, [send, state, ear, gazeRatio]);

  return (
    <main style={{ fontFamily: "system-ui", padding: 24, maxWidth: 720 }}>
      <h1>Wavelength — Student</h1>
      <p>
        Detection runs entirely in your browser. Video never leaves this
        device — only a one-per-second attention score is sent.
      </p>
      {/* eslint-disable-next-line jsx-a11y/media-has-caption */}
      <video ref={videoRef} autoPlay playsInline muted width={640} height={480} />
      <AttentionOverlay state={state} ear={ear} gazeRatio={gazeRatio} />
      <p>
        model: {ready ? "loaded" : "loading…"} · server:{" "}
        {connected ? "connected" : "offline"}
      </p>
    </main>
  );
}
