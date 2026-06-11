// Package aggregator turns per-student attention events into anonymized
// class-level statistics on a fixed interval (default: 1s window).
package aggregator

import "sync"

// Aggregator collects AttentionEvents and periodically emits AggregatedStats.
//
// Week 4 TODO:
//   - Ingest() called by the ws hub for every incoming event
//   - ticker goroutine computes AggregatedStats per session each second
//   - publish stats to subscribers (teacher dashboard connections / Redis pub-sub)
//   - k-anonymity: suppress breakdowns when TotalStudents < 5
type Aggregator struct {
	mu     sync.RWMutex
	latest map[string]map[string]AttentionEvent // sessionID -> studentID -> last event
	outCh  chan AggregatedStats
}

// New returns an Aggregator ready to receive events.
func New() *Aggregator {
	return &Aggregator{
		latest: make(map[string]map[string]AttentionEvent),
		outCh:  make(chan AggregatedStats, 64),
	}
}

// Ingest records the most recent event for a student.
// TODO(week4): implement, then wire to ws.Hub.
func (a *Aggregator) Ingest(ev AttentionEvent) {
	// TODO: a.mu.Lock(); a.latest[ev.SessionID][ev.StudentID] = ev
	_ = ev
}

// Stats returns the channel on which aggregated snapshots are emitted.
func (a *Aggregator) Stats() <-chan AggregatedStats { return a.outCh }

// Run starts the aggregation ticker. Blocks; call in a goroutine.
// TODO(week4): time.Ticker -> compute counts per session -> outCh.
func (a *Aggregator) Run() {
	// TODO: implement windowed aggregation loop
}
