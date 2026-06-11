"""
Wavelength analytics service (Week 6+).

Post-class aggregation, trend detection, and LLM-generated insights.
Receives session event history from the Go server (gRPC planned) and
serves analytics to the teacher dashboard.

Planned gRPC interface (week 6):

    service Analytics {
        // Go server streams a finished session's events for processing
        rpc IngestSession(stream AttentionEvent) returns (IngestAck);
        // Dashboard asks for the computed report
        rpc GetSessionReport(SessionRef) returns (SessionReport);
    }

Planned REST endpoints:

    POST /sessions/{id}/report     -> compute per-segment engagement report
    GET  /sessions/{id}/report     -> fetch computed report
    POST /sessions/{id}/insights   -> LLM: map engagement dips to slide/
                                      transcript content, suggest improvements
    GET  /teachers/{id}/trends     -> weekly engagement trends
"""

from fastapi import FastAPI

app = FastAPI(title="Wavelength Analytics", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
