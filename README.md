# Python DevSecOps CI/CD Platform

A practical, Python-first portfolio project that evolves from a working API and
continuous integration pipeline into a secure software delivery platform.

**Current milestone:** Phase 1 — local API and baseline CI. Deployment,
containerization, security gates, and observability are deliberately future phases.
No AWS resources are required for this milestone.

## Objective

Build, validate, secure, package and deploy a versioned Python service, then
prove which artifact is running using automated deployment verification. The API
is a small workload for exercising real engineering workflows, not the end goal.

## Delivery architecture (target)

```mermaid
flowchart LR
    A[Git push / pull request] --> B[CI: tests and quality]
    B --> C[Security gates]
    C --> D[Build container]
    D --> E[Scan and attest artifact]
    E --> F[Container registry]
    F --> G[Deploy to staging]
    G --> H[Smoke and readiness checks]
    H --> I[Approved promotion by digest]
    I --> J[Monitoring and recovery]
```

**Implemented today:** local service, automated tests and a baseline GitHub
Actions workflow definition. The target architecture diagram shows future work.

## Quick start (macOS / Linux)

Requirements: Git and Python 3.12 (or a compatible Python 3.11+ for local work).

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a second terminal:

```bash
curl --fail http://127.0.0.1:8000/healthz
curl --fail http://127.0.0.1:8000/readyz
curl --fail http://127.0.0.1:8000/api/v1/build
```

API docs: http://127.0.0.1:8000/docs

Expected build response:

```json
{"version":"0.1.0","commit":"local","environment":"local"}
```

Stop the server with Ctrl+C. To simulate a CI-generated build, run:

```bash
APP_VERSION=0.1.1 BUILD_SHA=a1b2c3d APP_ENV=test \
  python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

The sample SHA is illustrative; a real commit SHA will be injected during build.

## What is implemented?

| Component | Purpose |
|---|---|
| FastAPI | Small versioned, stateless deployment-verification workload |
| /healthz | Liveness check |
| /readyz | Readiness check for the application lifecycle |
| /api/v1/build | Non-sensitive version, commit and environment metadata |
| Configuration | Reject invalid environment or release metadata at startup |
| Automated tests | API contract, readiness, invalid settings and secret exclusion |
| GitHub Actions | Run tests on pushes and pull requests targeting main |

The readiness probe only checks lifecycle readiness in Phase 1; future
dependency checks must be added when the application actually has dependencies.

## Learning and evidence

See [Phase 1 lab](docs/phase-01-lab.md) for the hands-on steps and
[roadmap](docs/roadmap.md) for the future work. Keep your first local test output,
first green CI run, and an intentionally failing PR test as evidence.

## Security status

The initial workflow uses read-only repository permissions, no stored checkout
credentials, and no cloud credentials. This is **not yet a hardened DevSecOps
pipeline**. Dependency locking and hashes, action SHA pinning, SAST, secrets
and dependency scanning, container security, SBOM, signing/attestation and
deployment approval are upcoming milestones.
