package ws

// Role distinguishes the two kinds of connections the hub manages.
type Role string

const (
	RoleStudent Role = "student" // sends attention events
	RoleTeacher Role = "teacher" // receives aggregated stats
)

// Client is one WebSocket connection.
//
// Week 4 TODO: hold the *websocket.Conn (nhooyr.io/websocket), a buffered
// send channel, sessionID, and read/write pump goroutines.
type Client struct {
	ID        string
	SessionID string
	Role      Role
	send      chan []byte
}

// NewClient constructs a client shell (connection wiring comes in Week 4).
func NewClient(id, sessionID string, role Role) *Client {
	return &Client{ID: id, SessionID: sessionID, Role: role, send: make(chan []byte, 32)}
}
