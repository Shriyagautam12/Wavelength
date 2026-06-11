package api

import (
	"encoding/json"
	"net/http"
)

func handleHealth(w http.ResponseWriter, _ *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(map[string]string{"status": "ok"})
}

// handleStudentWS upgrades to WebSocket and streams attention events in.
// Week 4 TODO: websocket.Accept, register ws.Client{Role: student} with hub,
// decode aggregator.AttentionEvent JSON, forward to aggregator.Ingest.
func handleStudentWS(w http.ResponseWriter, _ *http.Request) {
	http.Error(w, "not implemented (week 4)", http.StatusNotImplemented)
}

// handleTeacherWS upgrades to WebSocket and streams aggregated stats out.
// Week 4 TODO: subscribe this connection to its session's AggregatedStats.
func handleTeacherWS(w http.ResponseWriter, _ *http.Request) {
	http.Error(w, "not implemented (week 4)", http.StatusNotImplemented)
}

// handleCreateSession creates a class session and returns its join code.
// Week 4 TODO: session.NewSession + Store.Create, return JSON.
func handleCreateSession(w http.ResponseWriter, _ *http.Request) {
	http.Error(w, "not implemented (week 4)", http.StatusNotImplemented)
}

// handleGetSession returns session metadata and participant count.
func handleGetSession(w http.ResponseWriter, _ *http.Request) {
	http.Error(w, "not implemented (week 4)", http.StatusNotImplemented)
}
