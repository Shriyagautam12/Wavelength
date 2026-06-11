// Package session models live class sessions and the students in them.
package session

import "time"

// Student is one connected participant in a session.
type Student struct {
	ID       string    `json:"id"`
	JoinedAt time.Time `json:"joined_at"`
	LastSeen time.Time `json:"last_seen"`
}

// Session is one live class: a teacher plus N students.
type Session struct {
	ID        string              `json:"id"`
	TeacherID string              `json:"teacher_id"`
	Students  map[string]*Student `json:"students"`
	CreatedAt time.Time           `json:"created_at"`
}

// NewSession creates an empty session for a teacher.
func NewSession(id, teacherID string) *Session {
	return &Session{
		ID:        id,
		TeacherID: teacherID,
		Students:  make(map[string]*Student),
		CreatedAt: time.Now(),
	}
}
