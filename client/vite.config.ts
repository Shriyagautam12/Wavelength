import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// MediaPipe Tasks Vision ships WASM that Vite must not pre-bundle, and
// SharedArrayBuffer (used by some WASM builds) requires cross-origin
// isolation headers in dev.
export default defineConfig({
  plugins: [react()],
  optimizeDeps: {
    exclude: ["@mediapipe/tasks-vision"],
  },
  server: {
    headers: {
      "Cross-Origin-Opener-Policy": "same-origin",
      "Cross-Origin-Embedder-Policy": "require-corp",
    },
  },
});
