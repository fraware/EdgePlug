# EdgePlug Marketplace

Go HTTP API and supporting services for the EdgePlug agent marketplace: PostgreSQL, Redis, MinIO, Prometheus/Grafana, and an optional **Electron** desktop app under `desktop/`.

This directory is part of the **[EdgePlug monorepo](../README.md)**. Clone the repository root, then work from `marketplace/`.

## Prerequisites

- **Go** 1.22+ (see `go.mod`)
- **Docker** with Compose v2 (`docker compose`)
- **Node.js** 20 LTS + npm (for `desktop/`)
- **k6** (optional, for load tests under `load-testing/`)

## Quick start (Docker Compose)

From the repository root:

```bash
cd marketplace
docker compose up -d

curl -s http://localhost:8080/health
```

Default URLs (see `docker-compose.yml` for exact host ports):

| Service | URL |
|---------|-----|
| API | http://localhost:8080 |
| Grafana | http://localhost:3000 (default `admin` / `admin`) |
| MinIO console | http://localhost:9001 |
| Prometheus (host mapping) | http://localhost:9091 |

## Local development (without Docker for the binary)

1. Start PostgreSQL (and Redis/MinIO if your config requires them), or use Compose for dependencies only.
2. Apply SQL under `migrations/` as needed.
3. Configure via environment variables (see `config` package / `docker-compose.yml` for names).
4. Run:

```bash
cd marketplace
go mod download
go run .
```

## Testing

```bash
cd marketplace
go test ./... -count=1
go test ./... -race -count=1
```

Load testing:

```bash
k6 run load-testing/k6-load-test.js
k6 run --env BASE_URL=http://localhost:8080 load-testing/k6-load-test.js
```

## Continuous integration

The repo runs **Marketplace** CI from the root (`.github/workflows/marketplace.yml`): Go tests with race detector, `golangci-lint`, `govulncheck`, Docker Compose smoke against `/health`, and SBOM generation on `main` / tags.

## SBOM (Software Bill of Materials)

Scripts and docs live in `sbom/`. Example:

```bash
chmod +x sbom/generate-sbom.sh
./sbom/generate-sbom.sh
```

## Desktop application

The Electron app lives in **`desktop/`** (not at repo root).

```bash
cd marketplace/desktop
npm ci
npm run dev
```

Build distributables: `npm run dist`, or platform-specific `dist:win` / `dist:mac` / `dist:linux`.

## Project layout

```
marketplace/
├── config/           # Configuration loading
├── handlers/         # HTTP handlers
├── middleware/       # Auth, logging, etc.
├── models/           # GORM models (Go)
├── services/         # Business logic
├── migrations/       # Database migrations
├── desktop/          # Electron client
├── load-testing/     # k6 scripts
├── sbom/             # SBOM generation
├── monitoring/       # Prometheus & Grafana provisioning
├── Dockerfile
├── docker-compose.yml
└── main.go
```

## API surface (overview)

Typical routes include authentication, agent CRUD, reviews, and admin endpoints. For the canonical list, inspect `main.go` and `handlers/`, or add an OpenAPI spec in a future change.

## Deployment notes

- **Compose:** `docker compose up -d` — scale with `docker compose up -d --scale marketplace=3` if your setup supports it.
- **Image:** `docker build -t edgeplug-marketplace:latest .` from `marketplace/`.
- **Kubernetes:** use your own manifests or Helm charts; none are required by this repository layout.

## Contributing

Use the repository-wide [CONTRIBUTING.md](../CONTRIBUTING.md) and [SECURITY.md](../SECURITY.md).

## License

Apache License 2.0 — see the repository root [LICENSE](../LICENSE).
