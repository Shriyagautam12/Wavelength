# Wavelength

**Privacy-first classroom engagement analytics, computed entirely on-device.**

Wavelength measures student attention during live online classes using in-browser
computer vision — gaze tracking, drowsiness detection, presence — then aggregates
anonymized signals across the class so teachers can see exactly *when* and *where*
in a lecture engagement dropped. Raw video never leaves the student's device; only
~50 bytes/second of attention scores are transmitted.

## Architecture

```
Student Browser                     Backend                       Teacher
┌──────────────────┐         ┌────────────────────┐         ┌───────────────┐
│ React + MediaPipe│ scores  │ Go API (:8080)     │  live    │ React         │
│ WASM (in-browser │────────▶│  WebSocket ingest  │─────────▶│ Dashboard     │
│ inference — video│  only   │  Session manager   │   ws     │ (Recharts)    │
│ stays local)     │         │  Aggregator        │          └───────────────┘
└──────────────────┘         │  Redis (live)      │
                             │  Postgres (history)│
                             │        │ gRPC      │
                             │  Python analytics  │
                             │  (FastAPI :8001)   │
                             │  + LLM insights    │
                             └────────────────────┘
```

## Repo layout

| Directory    | What it is                                           | Phase     |
|--------------|------------------------------------------------------|-----------|
| `vision/`    | Python desktop prototype — **runnable today**        | Week 1–2  |
| `client/`    | React student app (Vite + TS, MediaPipe WASM)        | Week 3+   |
| `server/`    | Go backend — WebSocket ingest, sessions, aggregation | Week 4+   |
| `dashboard/` | React teacher dashboard (Recharts)                   | Week 5+   |
| `analytics/` | Python FastAPI post-class analytics + LLM insights   | Week 6+   |

## Quick start

**Week 1 prototype (start here):**

```bash
make setup-vision
make run-vision        # press 'c' to calibrate gaze, 'q' to quit
```

**Other components:**

```bash
make setup-server && make run-server        # Go API on :8080 (stdlib only for now)
make setup-client && make run-client        # student app on :5173
make setup-dashboard && make run-dashboard  # teacher dashboard on :5174
make setup-analytics && make run-analytics  # FastAPI on :8001
```

> The Go server intentionally has **zero external dependencies** until Week 4 —
> `go build ./...` passes out of the box. Run `make server-deps` when you start
> implementing the real WebSocket layer (gin + nhooyr.io/websocket).

## 9-week roadmap

1. **Week 1** — Vision prototype: EAR drowsiness, iris gaze, head pose (`vision/`)
2. **Week 2** — Calibration, temporal smoothing, false-positive tuning on real users
3. **Week 3** — Port detection to browser (MediaPipe WASM in React, 2–3 fps)
4. **Week 4** — Go WebSocket ingestion, session model, Redis live state, load test
5. **Week 5** — Teacher live dashboard (engagement gauge, per-minute timeline)
6. **Week 6** — Post-class analytics, k-anonymity aggregation, weekly trends
7. **Week 7** — LLM layer: map engagement dips to lecture content, suggestions
8. **Week 8** — Auth, Docker Compose, deploy, demo GIF, polish
9. **Week 9** — Buffer + metrics: false-positive rate, CPU usage, concurrency numbers

## Privacy model

- All inference runs **on-device** (browser WASM). No video or images are uploaded.
- Clients emit one JSON attention event per second (state + EAR + gaze + head pose).
- Teacher views are **aggregated and anonymized** (k-anonymity: signals shown only
  when shared by ≥5 students). No per-student surveillance.

## Resume bullets this project earns

- Built privacy-first engagement analytics processing webcam video entirely
  on-device (MediaPipe WASM), transmitting only ~50 B/s of attention signals
- Designed Go WebSocket aggregation service handling N concurrent student
  sessions with sub-second dashboard latency
- Reduced false-positive distraction flags by X% using calibration + temporal
  smoothing over rolling windows

*(Replace N and X with your measured numbers in Week 9.)*
