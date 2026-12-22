# Portfolio roadmap

| Phase | Build | Evidence and acceptance criteria |
|---|---|---|
| 1 | FastAPI workload, configuration, automated tests, GitHub Actions | Local tests; successful CI run; failing check on a PR |
| 2 | Docker multi-stage image, non-root runtime, Docker Compose, local smoke checks | Reproducible build; container probe; inspect user and image size |
| 3 | Ruff, Bandit, pip-audit, secret scanning, deterministic lock and hash verification, SHA-pinned actions | Security findings reported; demonstrate a gate blocking a deliberately introduced issue without publishing secrets |
| 4 | Trivy image scan, SBOM, provenance/signing, GHCR publish for trusted branch | Report, immutable digest, authenticated publication, verify artifact |
| 5 | Local staging deployment using Compose, readiness/smoke gate, immutable release promotion | Health/version evidence, deploy by digest, rollback drill |
| 6 | Prometheus/Grafana, structured logs, SLO/alert concepts | Metrics dashboard, induced failure and operational runbook |
| 7 | Kubernetes locally, GitOps and cloud-ready IaC design | Local cluster deployment, manifest validation, policy and documented optional AWS extension |

No paid cloud services are needed for the first six phases. GitHub Actions and
registry use are subject to account quotas and settings; review those before
enabling publishing. For future AWS work, use an explicit cost estimate and
cleanup plan rather than provisioning cloud resources automatically.
