// Package ws holds the WebSocket hub: fan-in of student attention events,
// fan-out of aggregated stats to teacher dashboards.
package ws

// Hub routes messages between connected clients.
//
// Week 4 TODO:
//   - upgrade HTTP -> WebSocket in api handlers (nhooyr.io/websocket)
//   - student connections: read 1 event/sec, forward to aggregator.Ingest
//   - teacher connections: subscribe to aggregator.Stats() for their session
//   - heartbeat/ping, dead-connection cleanup
type Hub struct {
	clients    map[*Client]bool
	register   chan *Client
	unregister chan *Client
	broadcast  chan []byte
}

// NewHub returns a Hub ready to Run.
func NewHub() *Hub {
	return &Hub{
		clients:    make(map[*Client]bool),
		register:   make(chan *Client),
		unregister: make(chan *Client),
		broadcast:  make(chan []byte, 256),
	}
}

// Run processes register/unregister/broadcast events. Blocks; run in a goroutine.
func (h *Hub) Run() {
	for {
		select {
		case c := <-h.register:
			h.clients[c] = true
		case c := <-h.unregister:
			delete(h.clients, c)
		case msg := <-h.broadcast:
			// TODO(week4): write to each client's send channel, drop slow clients
			_ = msg
		}
	}
}
