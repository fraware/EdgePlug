# Security policy

## Supported versions

We aim to address security issues in the following areas when they are part of an active release line:

| Component | Notes |
|-----------|--------|
| `marketplace/` (Go API) | Primary backend surface |
| `ui/` | Design system and web-facing demo |
| `marketplace/desktop/` | Electron client |
| `runtime/` | Embedded firmware runtime |
| `models/` | ML pipeline tooling and training scripts |

Exact version support follows tagged releases when present; otherwise, treat `main` as the integration branch.

## Reporting a vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, report them privately:

1. Prefer opening a **private** security advisory for this repository (**Security** tab → **Report a vulnerability**), when that feature is enabled for the org or repository.
2. If advisories are not available, contact the maintainers through a private channel listed in the repository or organization profile (do not file a public issue for undisclosed vulnerabilities).

Include:

- Description of the issue and potential impact
- Steps to reproduce (proof-of-concept if safe to share)
- Affected components or paths (e.g. `marketplace/handlers/...`)

We will acknowledge receipt as soon as practical and coordinate a fix and disclosure timeline.

## Hardening references

- Dependency updates: Dependabot (`.github/dependabot.yml`)
- Go vulnerability scanning: `govulncheck` in CI
- Supply chain: SBOM artifacts for marketplace (see `marketplace/sbom/` and `.github/workflows/marketplace.yml` on `main` / tags)
- Release hygiene: [RELEASING.md](RELEASING.md) (branch protection, required checks)
