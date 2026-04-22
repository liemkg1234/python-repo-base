# Research Report: Python Developer & Deployer — Gaps Analysis

**Date:** 2026-04-22 | **Scope:** What's missing vs. a complete Python developer/deployer

---

## Executive Summary

Stack hiện tại đã solid cho development và local deployment. Gaps chính chia thành 3 nhóm: **Testing** (thiếu integration test + load test), **CI/CD** (hoàn toàn chưa có), và **Production Deployment** (Docker Compose → cần thêm orchestration hoặc ít nhất là IaC). Security và observability cũng còn thiếu một vài mảng quan trọng.

---

## Gap Analysis theo nhóm

### 🔴 CI/CD — Chưa có gì

**Hiện tại:** Chỉ có `just start` / `just stop` manual.

**Thiếu:**
- **GitHub Actions** (hoặc GitLab CI) — auto build, test, deploy khi push/merge
- **Auto build Docker images** và push lên registry (GHCR, ECR, Docker Hub)
- **Auto deploy** khi merge vào `main`/`dev`
- **Branch protection** + required checks trước khi merge

**Tối thiểu cần có:**
```yaml
# .github/workflows/ci.yml
on: [push, pull_request]
jobs:
  test:
    steps:
      - run: pip install uv && uv run ruff check .
      - run: uv run pytest
  build:
    steps:
      - run: docker build app/my-app
```

---

### 🔴 Testing — Thiếu integration + load test

**Hiện tại:** curl manual + pytest khi cần.

**Thiếu:**
| Type | Tool | Mục đích |
|---|---|---|
| Integration test | `pytest` + `httpx.AsyncClient` | Test API thật với DB |
| Load/stress test | `locust` hoặc `k6` | Đo latency, throughput, breaking point |
| Contract test | Pydantic schema validation | Đảm bảo API contract không break |
| Mutation test | `mutmut` | Verify tests actually catch bugs |

**Tối thiểu:** `locust` để biết hệ thống chịu được bao nhiêu request/s trước khi deploy production.

---

### 🟡 Deployment — Docker Compose đủ cho 1 server, không scale

**Hiện tại:** Docker Compose trên 1 máy.

**Thiếu cho production thực sự:**
| Need | Tool | Note |
|---|---|---|
| Multi-node scaling | **Kubernetes** hoặc Docker Swarm | Compose chỉ chạy 1 host |
| IaC | **Terraform** | Reproducible infra, không click-ops |
| Secrets management | **HashiCorp Vault** hoặc AWS Secrets Manager | Thay .env file |
| Rolling deploy (zero downtime) | K8s rolling update hoặc Coolify/Dokploy | Compose không có |

**Practical cho solo/small team:** Dùng **Coolify** hoặc **Dokploy** (self-hosted PaaS) — wraps Docker Compose với UI, auto deploy từ git, không cần học K8s.

---

### 🟡 Observability — Thiếu alerting + Celery monitoring

**Hiện tại:** Grafana Alloy (logs + metrics) + Langfuse (LLM tracing).

**Thiếu:**
- **Alerting rules** — Grafana alerts khi error rate tăng, latency cao, disk đầy
- **Celery monitoring** — [Flower](https://flower.readthedocs.io/) (web UI cho Celery tasks, queues, workers)
- **Uptime monitoring** — external ping (Uptime Kuma, Better Uptime) — biết khi server down từ ngoài vào
- **APM** — Application Performance Monitoring: tracing từng request end-to-end (Jaeger, Tempo)

---

### 🟡 Security — Thiếu scanning + secrets rotation

**Hiện tại:** API key auth, input validation via Pydantic, no secrets in code.

**Thiếu:**
- **Dependency vulnerability scanning** — `pip-audit` hoặc `safety` trong CI — phát hiện CVE trong libraries
- **Secret scanning** — `gitleaks` / GitHub secret scanning — prevent accidental commit của keys
- **Rate limiting** — chưa có (đã đề cập trước)
- **SAST** — Static Analysis Security Testing: `bandit` scan Python code cho common vulnerabilities
- **Secrets rotation** — .env files dùng long-lived keys, không rotate

**Quick win:** Thêm vào pre-commit:
```yaml
# .pre-commit-config.yaml
- repo: https://github.com/gitleaks/gitleaks
  hooks:
    - id: gitleaks
- repo: https://github.com/PyCQA/bandit
  hooks:
    - id: bandit
```

---

### 🟢 Developer Experience — Nice to have

**Thiếu:**
| Item | Tool | Value |
|---|---|---|
| Type checking | `mypy` hoặc `pyright` | Catch type errors before runtime |
| API docs | FastAPI auto `/docs` đã có — nhưng chưa có Postman/Bruno collection | Share với team/client |
| Database migrations | `alembic` | Schema changes có version history |
| Hot reload cho agent-server | Volume mount trong docker_local | Hiện phải `just start` mỗi lần sửa |
| `.env` validation | Pydantic settings startup check | Fail fast nếu thiếu required vars |

---

## Priority Matrix

| Gap | Effort | Impact | Priority |
|---|---|---|---|
| GitHub Actions CI (lint + test) | 2h | 🔴 Catch bugs before merge | 1 |
| Flower (Celery monitoring) | 30min | 🟡 Debug queue issues | 2 |
| `pip-audit` + `gitleaks` in pre-commit | 30min | 🔴 Security baseline | 3 |
| `locust` load test | 2h | 🟡 Know capacity before prod | 4 |
| Uptime monitoring (Uptime Kuma) | 1h | 🟡 Know when down | 5 |
| Alembic migrations | 3h | 🟡 DB schema management | 6 |
| Coolify/Dokploy (zero-downtime deploy) | 4h | 🟡 Production deploy UX | 7 |
| `mypy` type checking | 2h | 🟢 Code quality | 8 |
| Terraform IaC | 1-2 days | 🟢 Reproducible infra | 9 |
| Kubernetes | 1 week | 🟢 Only if scale needed | 10 |

---

## Tóm tắt — Cần thêm gì

**Để gọi là "production-ready Python developer":**
1. CI/CD pipeline (GitHub Actions)
2. Security scanning (gitleaks, pip-audit, bandit)
3. Load testing (locust)
4. Celery monitoring (Flower)

**Để gọi là "production-ready deployer":**
1. Zero-downtime deploy strategy
2. Alerting rules (Grafana)
3. Uptime monitoring external
4. Secrets rotation policy

---

## Unresolved Questions
- Team size? Solo dev → Coolify đủ. Team → cân nhắc K8s
- Cloud hay self-hosted? AWS → ECS/EKS. Self-hosted → Coolify/Dokploy
- Có dùng vector DB không? EMBEDDING_MODEL trong .env gợi ý RAG nhưng chưa thấy Qdrant/Pinecone
