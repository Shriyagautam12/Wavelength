// useAttentionTracker — Week 3 core.
//
// In-browser port of vision/attention_detector.py:
//   FaceLandmarker (MediaPipe WASM) -> EAR + iris gaze -> smoothed state.
// Runs at 2-3 fps to keep CPU low on budget laptops.
//
// TODO(week3):
//   1. createFaceLandmarker with refineLandmarks (iris) enabled
//   2. getUserMedia -> videoRef, detectForVideo loop throttled to ~3 fps
//   3. port eyeAspectRatio / gazeRatio math from the Python prototype
//   4. port AttentionTracker temporal smoothing (deque -> ring buffer)
//   5. calibration step: 5s "look at the corners" flow stored per device

import { useEffect, useRef, useState } from "react";
// import { FaceLandmarker, FilesetResolver } from "@mediapipe/tasks-vision";

export type AttentionState = "ATTENTIVE" | "DISTRACTED" | "DROWSY" | "ABSENT";

export interface AttentionReading {
  videoRef: React.RefObject<HTMLVideoElement>;
  state: AttentionState;
  ear: number;
  gazeRatio: number;
  ready: boolean;
}

export function useAttentionTracker(): AttentionReading {
  const videoRef = useRef<HTMLVideoElement>(null);
  const [state] = useState<AttentionState>("ABSENT");
  const [ear] = useState(0);
  const [gazeRatio] = useState(0);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    let cancelled = false;

    async function init() {
      // TODO(week3): load FilesetResolver from CDN WASM bundle,
      // create FaceLandmarker({ numFaces: 1, refineLandmarks: true }),
      // start webcam, run detection loop with setInterval(..., 333).
      if (!cancelled) setReady(false);
    }

    void init();
    return () => {
      cancelled = true;
      // TODO(week3): stop webcam tracks, close landmarker
    };
  }, []);

  return { videoRef, state, ear, gazeRatio, ready };
}
