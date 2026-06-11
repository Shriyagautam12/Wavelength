package aggregator

import "time"

// AttentionEvent is one per-second signal from a student client.
// Mirrors the JSON emitted by vision/attention_detector.py and, later,
// the browser client (client/src/hooks/useAttentionTracker.ts).
type AttentionEvent struct {
	StudentID string    `json:"student_id"`
	SessionID string    `json:"session_id"`
	Timestamp time.Time `json:"timestamp"`
	State     string    `json:"state"` // ATTENTIVE | DISTRACTED | DROWSY | ABSENT
	EAR       float64   `json:"ear"`
	GazeRatio float64   `json:"gaze_ratio"`
}

// AggregatedStats is one class-level snapshot pushed to teacher dashboards.
// Per-student identity is intentionally absent (k-anonymity lives here).
type AggregatedStats struct {
	SessionID       string    `json:"session_id"`
	Timestamp       time.Time `json:"timestamp"`
	AttentiveCount  int       `json:"attentive_count"`
	DistractedCount int       `json:"distracted_count"`
	DrowsyCount     int       `json:"drowsy_count"`
	AbsentCount     int       `json:"absent_count"`
	TotalStudents   int       `json:"total_students"`
}
