# New Relic demo (Docker Compose)

1. cp .env.example .env   # fill in NEW_RELIC_LICENSE_KEY
2. docker compose up --build
3. App: http://localhost:8000  (/, /work, /error, /health)
4. In New Relic: APM & Services -> nr-demo-app (data appears in ~1-2 min)

Optional ingest job (uses ../newrelic-ingest):
   docker compose --profile ingest run --rm ingest
Query: SELECT * FROM DemoIngest SINCE 30 minutes ago
