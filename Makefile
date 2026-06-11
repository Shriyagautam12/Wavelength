.PHONY: setup-vision run-vision setup-server run-server build-server \
        setup-client run-client setup-dashboard run-dashboard \
        setup-analytics run-analytics

# ---------------------------------------------------------------- vision ----
setup-vision:
	cd vision && python3 -m venv venv && venv/bin/pip install -r requirements.txt

run-vision:
	cd vision && venv/bin/python attention_detector.py

# ---------------------------------------------------------------- server ----
setup-server:
	cd server && go mod tidy

# Week 4: add real deps when implementing WebSocket ingestion
server-deps:
	cd server && go get github.com/gin-gonic/gin nhooyr.io/websocket && go mod tidy

build-server:
	cd server && go build ./...

run-server:
	cd server && go run ./cmd/server

# ---------------------------------------------------------------- client ----
# Scaffold is pre-created (package.json included) — just install.
setup-client:
	cd client && npm install

run-client:
	cd client && npm run dev

# ------------------------------------------------------------- dashboard ----
setup-dashboard:
	cd dashboard && npm install

run-dashboard:
	cd dashboard && npm run dev

# ------------------------------------------------------------- analytics ----
setup-analytics:
	cd analytics && python3 -m venv venv && venv/bin/pip install -r requirements.txt

run-analytics:
	cd analytics && venv/bin/uvicorn main:app --reload --port 8001
