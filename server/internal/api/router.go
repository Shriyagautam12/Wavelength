// Package api wires HTTP routes. Stdlib ServeMux for now; Week 4 may swap
// to gin once real middleware (auth, CORS, logging) is needed.
package api

import "net/http"

// NewRouter returns the HTTP handler for the Wavelength server.
func NewRouter() http.Handler {
	mux := http.NewServeMux()

	mux.HandleFunc("GET /health", handleHealth)

	// Week 4 TODO: WebSocket upgrade endpoints
	mux.HandleFunc("GET /ws/student", handleStudentWS) // ingest attention events
	mux.HandleFunc("GET /ws/teacher", handleTeacherWS) // push aggregated stats

	// Week 4 TODO: session lifecycle REST endpoints
	mux.HandleFunc("POST /api/sessions", handleCreateSession)
	mux.HandleFunc("GET /api/sessions/{id}", handleGetSession)

	return mux
}
