// Wavelength server entrypoint.
//
// Stdlib-only for now so `go build ./...` passes with zero external deps.
// Week 4: run `make server-deps` and swap the mux for gin + nhooyr.io/websocket.
package main

import (
	"log"
	"net/http"

	"github.com/wavelength/server/internal/api"
)

func main() {
	router := api.NewRouter()
	addr := ":8080"
	log.Printf("wavelength server listening on %s", addr)
	if err := http.ListenAndServe(addr, router); err != nil {
		log.Fatalf("server failed: %v", err)
	}
}
