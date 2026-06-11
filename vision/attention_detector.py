"""
Wavelength — Attention Detector (Week 1 Prototype)
===================================================
Real-time attention state detection from webcam using MediaPipe Face Mesh.

States:   ATTENTIVE | DISTRACTED | DROWSY | ABSENT
Signals:  Eye Aspect Ratio (EAR), iris-based gaze ratio, head pose (yaw/pitch)
Output:   1 JSON event/sec on stdout — the exact payload the Go backend
          will ingest over WebSocket in Week 4.

Run:
    make setup-vision && make run-vision
Keys:
    c — calibrate gaze center (look at screen center first)
    m — toggle face mesh overlay
    q — quit
"""

import json
import time
from collections import deque

import cv2
import numpy as np
import mediapipe as mp

# ---------------------------------------------------------------------------
# Landmark indices (MediaPipe Face Mesh, refine_landmarks=True → 478 points)
# ---------------------------------------------------------------------------
RIGHT_EYE_EAR = [33, 160, 158, 133, 153, 144]   # p1..p6
LEFT_EYE_EAR = [362, 385, 387, 263, 373, 380]

LEFT_IRIS_CENTER = 468    # iris landmarks 468–472 (left), 473–477 (right)
RIGHT_IRIS_CENTER = 473
LEFT_EYE_CORNERS = (33, 133)
RIGHT_EYE_CORNERS = (362, 263)

POSE_LANDMARKS = [1, 152, 33, 263, 61, 291]  # nose, chin, eyes, mouth corners
POSE_MODEL_3D = np.array([
    (0.0, 0.0, 0.0), (0.0, -63.6, -12.5),
    (-43.3, 32.7, -26.0), (43.3, 32.7, -26.0),
    (-28.9, -28.9, -24.1), (28.9, -28.9, -24.1),
], dtype=np.float64)

# ---------------------------------------------------------------------------
# Thresholds — tune in Week 2 with real users / lighting / webcams
# ---------------------------------------------------------------------------
EAR_DROWSY_THRESHOLD = 0.21
EAR_DROWSY_SECONDS = 1.5          # blinks last ~0.3s; sustained closure = drowsy
GAZE_OFF_TOLERANCE = 0.35         # deviation from calibrated neutral gaze
HEAD_YAW_LIMIT_DEG = 25.0
HEAD_PITCH_LIMIT_DEG = 20.0
DISTRACTED_SECONDS = 5.0          # use ~15s in production
SMOOTHING_WINDOW = 10             # frames, majority vote


def eye_aspect_ratio(lm, idx, w, h):
    """EAR = (|p2-p6| + |p3-p5|) / (2 * |p1-p4|). Low EAR = eye closed."""
    p = np.array([(lm[i].x * w, lm[i].y * h) for i in idx])
    v = np.linalg.norm(p[1] - p[5]) + np.linalg.norm(p[2] - p[4])
    return v / (2.0 * np.linalg.norm(p[0] - p[3]) + 1e-6)


def gaze_ratio(lm, iris_idx, corners, w, h):
    """Iris position along the eye's horizontal axis, normalized to [-1, +1]."""
    iris = np.array([lm[iris_idx].x * w, lm[iris_idx].y * h])
    c1 = np.array([lm[corners[0]].x * w, lm[corners[0]].y * h])
    c2 = np.array([lm[corners[1]].x * w, lm[corners[1]].y * h])
    axis = c2 - c1
    t = np.dot(iris - c1, axis) / (np.dot(axis, axis) + 1e-6)  # 0..1
    return float((t - 0.5) * 2.0)


def head_pose(lm, w, h):
    """(yaw, pitch) in degrees via solvePnP against a generic 3D face model."""
    img_pts = np.array([(lm[i].x * w, lm[i].y * h) for i in POSE_LANDMARKS],
                       dtype=np.float64)
    cam = np.array([[w, 0, w / 2], [0, w, h / 2], [0, 0, 1]], dtype=np.float64)
    ok, rvec, _ = cv2.solvePnP(POSE_MODEL_3D, img_pts, cam, np.zeros((4, 1)),
                               flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok:
        return 0.0, 0.0
    rot, _ = cv2.Rodrigues(rvec)
    sy = np.sqrt(rot[0, 0] ** 2 + rot[1, 0] ** 2)
    pitch = float(np.degrees(np.arctan2(-rot[2, 0], sy)))
    yaw = float(np.degrees(np.arctan2(rot[1, 0], rot[0, 0])))
    return yaw, pitch


class AttentionTracker:
    """Raw per-frame signals → smoothed attention state machine."""

    def __init__(self):
        self.history = deque(maxlen=SMOOTHING_WINDOW)
        self.eyes_closed_since = None
        self.gaze_off_since = None
        self.gaze_center = 0.0

    def calibrate(self, gaze):
        self.gaze_center = gaze

    def update(self, face_found, ear, gaze, yaw, pitch):
        now = time.time()
        raw = "ATTENTIVE"

        if not face_found:
            raw = "ABSENT"
            self.eyes_closed_since = None
            self.gaze_off_since = None
        else:
            if ear < EAR_DROWSY_THRESHOLD:
                self.eyes_closed_since = self.eyes_closed_since or now
                if now - self.eyes_closed_since >= EAR_DROWSY_SECONDS:
                    raw = "DROWSY"
            else:
                self.eyes_closed_since = None

            gaze_off = abs(gaze - self.gaze_center) > GAZE_OFF_TOLERANCE
            head_off = abs(yaw) > HEAD_YAW_LIMIT_DEG or abs(pitch) > HEAD_PITCH_LIMIT_DEG
            if (gaze_off or head_off) and raw != "DROWSY":
                self.gaze_off_since = self.gaze_off_since or now
                if now - self.gaze_off_since >= DISTRACTED_SECONDS:
                    raw = "DISTRACTED"
            elif raw != "DROWSY":
                self.gaze_off_since = None

        self.history.append(raw)
        return max(set(self.history), key=self.history.count)


STATE_COLORS = {
    "ATTENTIVE": (80, 200, 120),
    "DISTRACTED": (60, 160, 255),
    "DROWSY": (60, 60, 230),
    "ABSENT": (130, 130, 130),
}


def main():
    mp_face = mp.solutions.face_mesh
    drawing = mp.solutions.drawing_utils
    styles = mp.solutions.drawing_styles
    face_mesh = mp_face.FaceMesh(max_num_faces=1, refine_landmarks=True,
                                 min_detection_confidence=0.5,
                                 min_tracking_confidence=0.5)

    cap = cv2.VideoCapture(0)
    tracker = AttentionTracker()
    last_emit = 0.0
    show_mesh = False

    print("Wavelength vision prototype. 'c' = calibrate, 'm' = mesh, 'q' = quit.\n")

    while cap.isOpened():
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)
        h, w = frame.shape[:2]
        results = face_mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        ear = gaze = yaw = pitch = 0.0
        face_found = bool(results.multi_face_landmarks)

        if face_found:
            face = results.multi_face_landmarks[0]
            lm = face.landmark
            ear = (eye_aspect_ratio(lm, LEFT_EYE_EAR, w, h)
                   + eye_aspect_ratio(lm, RIGHT_EYE_EAR, w, h)) / 2.0
            gaze = (gaze_ratio(lm, LEFT_IRIS_CENTER, LEFT_EYE_CORNERS, w, h)
                    + gaze_ratio(lm, RIGHT_IRIS_CENTER, RIGHT_EYE_CORNERS, w, h)) / 2.0
            yaw, pitch = head_pose(lm, w, h)

            if show_mesh:
                drawing.draw_landmarks(
                    frame, face, mp_face.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=styles.get_default_face_mesh_tesselation_style())

            # iris dots + gaze arrow from nose tip
            for idx in (LEFT_IRIS_CENTER, RIGHT_IRIS_CENTER):
                cv2.circle(frame, (int(lm[idx].x * w), int(lm[idx].y * h)),
                           3, (255, 255, 0), -1)
            nose = (int(lm[1].x * w), int(lm[1].y * h))
            tip = (int(nose[0] + (gaze - tracker.gaze_center) * 150),
                   int(nose[1] + np.clip(pitch, -45, 45) * 2))
            cv2.arrowedLine(frame, nose, tip, (0, 255, 255), 2, tipLength=0.3)

        state = tracker.update(face_found, ear, gaze, yaw, pitch)

        # 1 event/sec — same schema the Go WebSocket ingest expects (Week 4)
        now = time.time()
        if now - last_emit >= 1.0:
            print(json.dumps({
                "timestamp": int(now),
                "state": state,
                "ear": round(ear, 3),
                "gaze_ratio": round(gaze, 3),
                "head_pose": {"yaw": round(yaw, 1), "pitch": round(pitch, 1)},
            }))
            last_emit = now

        color = STATE_COLORS[state]
        cv2.rectangle(frame, (0, 0), (w, 50), color, -1)
        cv2.putText(frame, state, (15, 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)
        cv2.putText(frame,
                    f"EAR {ear:.2f}  gaze {gaze:+.2f}  yaw {yaw:+.0f}  pitch {pitch:+.0f}",
                    (15, h - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)

        cv2.imshow("Wavelength — Attention Detector", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        if key == ord("c"):
            tracker.calibrate(gaze)
            print(f"# calibrated gaze center -> {gaze:+.3f}")
        if key == ord("m"):
            show_mesh = not show_mesh

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
