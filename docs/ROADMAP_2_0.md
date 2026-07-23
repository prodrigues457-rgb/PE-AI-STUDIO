# PE AI Studio — Roadmap 2.0

**Document type:** Official implementation roadmap  
**Version:** 2.1  
**Date:** 2026-07-22  
**Status:** Active  
**Audience:** Engineering, architecture, product, leadership  
**Author:** Chief Software Architect

Architecture v1.0 is **approved**. Documentation Closure Gate v1.3.2 is **GO**. The project enters the **implementation era**.

**Related:** [Executive Summary](ROADMAP_EXECUTIVE_SUMMARY.md) · [Architecture Index](architecture/README.md) · [API Architecture — Future Evolution](architecture/API_ARCHITECTURE.md#future-evolution) · [Sprint 2 Plan](SPRINT_2_IMPLEMENTATION_PLAN.md) · [Implementation Readiness v4.0](IMPLEMENTATION_READINESS_REPORT.md) · [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md)

---

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 2.1 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 → Phase 2 next |
| **Related Sprint** | 1.4 complete |
| **Related ADRs** | ADR-0001, ADR-0013–0015, ADR-0025, ADR-0027 |
| **Owner** | Chief architect |
| **Last Reviewed** | 2026-07-22 |

---

## 1. Overview

Seven phases deliver the ATLAS Project Brain critical path from foundation to production. Inner layers (domain, application) remain stable; outer layers (infrastructure, presentation) evolve per the **extend, do not invade** principle.

```mermaid
flowchart LR
    P1[Phase 1 Foundation] --> P2[Phase 2 Persistence]
    P2 --> P3[Phase 3 Messaging]
    P3 --> P4[Phase 4 Authentication]
    P4 --> P5[Phase 5 AI Orchestration]
    P5 --> P6[Phase 6 Observability]
    P6 --> P7[Phase 7 Production]
```

| Phase | Name | Tag | Status |
|-------|------|-----|--------|
| **1** | Foundation | `v1.0.0` | **Complete** |
| **2** | Persistence | `v1.1.0` | **Next** |
| **3** | Messaging | `v1.2.0` | Planned |
| **4** | Authentication | `v1.3.0` | Planned |
| **5** | AI Orchestration | `v1.4.0` | Planned |
| **6** | Observability | `v1.5.0` | Planned |
| **7** | Production | `v2.0.0` | Planned |

**Architecture release (parallel):** `arch-v1.0.0` — documentation governance; independent of implementation tags.

**Implementation truth:** [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) · **Deferred work:** [Implementation Readiness §F](IMPLEMENTATION_READINESS_REPORT.md)

---

## Phase 1 — Foundation

**Status:** Complete (Sprint 0 → Sprint 1.4)  
**Release:** `v1.0.0` · `arch-v1.0.0`

### Objectives

- Establish Project Brain as the reference bounded context for Architecture v1.0
- Prove Clean Architecture four-layer structure in code ([ADR-0001](../adr/0001-clean-architecture-layers.md))
- Deliver domain aggregate, application use cases, in-memory persistence, and REST API
- Close architecture documentation gate (v1.3.2)
- Establish CI, import-linter, and documentation governance

### Deliverables

| Category | Item |
|----------|------|
| **Code** | `src/atlas/project_brain/` — domain, application, infrastructure, api |
| **Port** | `ProjectBrainRepository` in `domain/ports/` ([ADR-0027](../adr/0027-repository-port-placement.md)) |
| **Adapter** | `InMemoryProjectBrainRepository` |
| **API** | FastAPI, OpenAPI, Create/Get project brain endpoints |
| **Tests** | 142 passing; unit + integration |
| **Docs** | Layer architecture, C4, GOVERNANCE v2.1, Quality Gates |
| **ADRs** | Registry 0001–0027 continuous |
| **Validation** | [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) |

### Dependencies

- Sprint 0 engineering scaffold (CI, import-linter, package structure)
- Sprint 1 gate approval (historical — [Implementation Readiness](IMPLEMENTATION_READINESS_REPORT.md))

### Risks

| Risk | Status |
|------|--------|
| God aggregate complexity | Mitigated — reference facets |
| Port placement ambiguity | **Resolved** — ADR-0027 |
| Documentation drift | **Resolved** — Readiness v4.0 + docs-check |
| Sprint 1.4 code not on `main` | **Open** — housekeeping before Phase 2 |

### Definition of Done

- [x] Four-layer Project Brain implemented
- [x] 142 tests; `make ci` green
- [x] Architecture Documentation Gate v1.3.2 GO
- [x] Layer docs + ADR registry complete
- [ ] `v1.0.0` + `arch-v1.0.0` tagged on `main`
- [ ] `develop` branch bootstrapped

### Expected ADRs

| ADR | Role |
|-----|------|
| ADR-0001 | Four-layer structure — **Implemented** |
| ADR-0003 | Project Brain aggregate — **Implemented** |
| ADR-0015–0018 | Authorship, workflow, decisions, geometry — **Implemented** |
| ADR-0025 | Presentation layer — **Implemented** |
| ADR-0027 | Port placement — **Implemented** |
| ADR-0026 | No shared/contracts — **Honored** |

*No new ADRs required for Phase 1 close.*

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | Full Project Brain model |
| Application | 8 use cases |
| Infrastructure | In-memory repository only |
| Presentation | FastAPI composition root |
| Platform | Other BCs — scaffold only |

---

## Phase 2 — Persistence

**Status:** Next  
**Release:** `v1.1.0`  
**Plan:** [Sprint 2 Implementation Plan](SPRINT_2_IMPLEMENTATION_PLAN.md)

### Objectives

- Replace in-memory storage with durable SQLite (dev/CI) and PostgreSQL (prod) adapters
- Introduce migrations, mappers, and env-driven adapter selection at composition root
- Prove hexagonal swappable persistence without domain or application changes

### Deliverables

- `SqliteProjectBrainRepository`, `PostgresProjectBrainRepository`
- `ProjectBrainMapper` (whole-aggregate snapshot)
- Alembic migrations under `infrastructure/persistence/`
- `PE_REPOSITORY_ADAPTER` factory in composition root
- SQLite integration tests; port contract test suite
- [SPRINT_2_VALIDATION.md](SPRINT_2_VALIDATION.md)

### Dependencies

- Phase 1 complete on `main`
- Stable `ProjectBrainRepository` port (frozen)
- [ADR-0027](../adr/0027-repository-port-placement.md) implemented

### Risks

| Risk | Mitigation |
|------|------------|
| Mapper round-trip data loss | Entity-level mapper tests |
| Normalized schema scope creep | Snapshot-only in Phase 2 |
| Transaction scope for Phase 3 | Document UoW extension point |

### Definition of Done

- [ ] Both adapters pass port contract tests (all 5 methods)
- [ ] REST create/get survives process restart (SQLite)
- [ ] Domain and application signatures unchanged
- [ ] `make ci` + `make docs-check` green
- [ ] IMPLEMENTATION_VERSION → Sprint 2
- [ ] Tag `v1.1.0`

### Expected ADRs

| ADR | Status |
|-----|--------|
| **ADR-0028** — Project Brain persistence technology (SQLAlchemy, Alembic, drivers) | **New — required before code** |
| ADR-0027 | Reference only — no change |
| ADR-0022 | Interim env vars; full bootstrap deferred to Phase 7 |

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | **None** |
| Application | **None** |
| Infrastructure | **Major** — adapters, persistence, mappers, migrations |
| Presentation | **Minor** — composition root factory only |

---

## Phase 3 — Messaging

**Status:** Planned  
**Release:** `v1.2.0`

### Objectives

- Dispatch domain events to cross-context subscribers after successful persistence
- Implement in-process event bus as first messaging adapter
- Wire application layer event publication without presentation or domain framework imports
- Prepare inter-engine communication per [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md)

### Deliverables

- `DomainEventPublisher` port (application-facing)
- In-process event bus infrastructure adapter
- Use cases publish aggregate events post-`save()`
- Transactional outbox or UoW (if persist + publish atomicity required)
- Cross-context subscriber stubs (handlers in other BC scaffolds)
- Integration test: use case → event received by subscriber
- [SPRINT_3_VALIDATION.md](SPRINT_3_VALIDATION.md) *(to create)*

### Dependencies

- **Phase 2 complete** — durable persistence required before reliable messaging
- Domain events already collected on aggregate (Phase 1)
- ADR-0013 accepted

### Risks

| Risk | Mitigation |
|------|------------|
| Dual-write inconsistency (DB + bus) | Outbox ADR if needed |
| Event ordering across contexts | In-process first; broker in Phase 7 |
| Premature distributed messaging | No broker until Phase 7 |

### Definition of Done

- [ ] All Phase 1 domain events dispatchable after successful use cases
- [ ] At least one subscriber receives `ProjectBrainCreated` in integration test
- [ ] No FastAPI or broker SDK imports in domain/application
- [ ] Sprint 3 validation report approved
- [ ] Tag `v1.2.0`

### Expected ADRs

| ADR | Status |
|-----|--------|
| ADR-0013 | **Implementação** — primary authority |
| **ADR-0029** — Event publication pattern (on-aggregate vs port; dispatch timing) | **New — likely** |
| **ADR-0030** — Transactional outbox (if persist + publish must be atomic) | **New — conditional** |

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | **Minimal** — events exist; no new framework |
| Application | **Moderate** — dispatch after use case success |
| Infrastructure | **Major** — event bus adapter; optional outbox table |
| Presentation | **Minor** — composition root wiring |

---

## Phase 4 — Authentication

**Status:** Planned  
**Release:** `v1.3.0`

### Objectives

- Verify caller identity at HTTP boundary before use case invocation
- Enforce route-level authorization policies
- Preserve separation: authentication (who calls) vs domain authorship (who authored) per [ADR-0015](../adr/0015-human-actors-authorship-preservation.md)

### Deliverables

- Authentication middleware (JWT and/or API key — provider TBD)
- OpenAPI security scheme
- Protected Project Brain endpoints (401/403)
- Verified `ActorId` injected into commands at presentation boundary
- Auth integration tests (valid token, expired, missing)
- [SPRINT_4_VALIDATION.md](SPRINT_4_VALIDATION.md) *(to create)*

### Dependencies

- Phase 2 persistence (session/actor storage may use DB)
- Phase 3 messaging (optional — audit events on auth failure)
- ADR-0015 enforced in domain (already)

### Risks

| Risk | Mitigation |
|------|------------|
| JWT identity conflated with domain authorship | ADR-0015 separation in reviews |
| Auth logic in domain | Presentation + application only |
| Full IAM scope creep | Project Brain endpoints only |

### Definition of Done

- [ ] All exposed REST endpoints require authentication
- [ ] AuthorshipGuard still rejects AI-only decision authors
- [ ] Domain layer has zero auth-provider imports
- [ ] Sprint 4 validation report approved
- [ ] Tag `v1.3.0`

### Expected ADRs

| ADR | Status |
|-----|--------|
| ADR-0015 | **Implementação** — authorship rules unchanged |
| **ADR-0031** — Authentication provider and token strategy (JWT vs API key) | **New — required** |
| **ADR-0032** — Authorization policy placement (presentation vs application) | **New — likely** |

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | **None** |
| Application | **Minor** — receives verified actor context |
| Infrastructure | **Optional** — token validation adapter |
| Presentation | **Major** — middleware, security scheme, Depends |

---

## Phase 5 — AI Orchestration

**Status:** Planned  
**Release:** `v1.4.0`

### Objectives

- Integrate AI through isolated `ai_gateway` module ([ADR-0014](../adr/0014-ai-gateway-isolation.md))
- Orchestrate document ingestion and metadata enrichment pipelines
- Expose additional use cases via REST (target 4–6 of 8)
- Enforce human authorship invariants under AI-assisted flows

### Deliverables

- AI gateway port implementations (LLM provider abstraction)
- Ingestion orchestration use case(s)
- `RegisterDocumentMetadata` → optional AI enrichment path with human review gate
- Import-linter enforcement — no `ai_gateway` from domain/application
- End-to-end ingestion integration test
- [SPRINT_5_VALIDATION.md](SPRINT_5_VALIDATION.md) *(to create)*

### Dependencies

- Phase 4 authentication (AI operations require identified actor)
- Phase 3 messaging (downstream notification on ingestion complete)
- Phase 2 persistence (store extraction results)
- PRD-001 metadata-first scope boundary

### Risks

| Risk | Mitigation |
|------|------------|
| AI bypasses authorship rules | AuthorshipGuard + ADR-0015 tests |
| ai_gateway import violations | Expand import-linter contracts |
| RAG/knowledge graph scope creep | Orchestration only; Knowledge Model BC later |
| Unbounded LLM cost/latency | Gateway rate limits; async in Phase 7 |

### Definition of Done

- [ ] All AI calls route through `ai_gateway`
- [ ] No AI SDK imports in domain/application
- [ ] At least one ingestion orchestration path tested E2E
- [ ] Authorship invariants hold with AI in loop
- [ ] Tag `v1.4.0`

### Expected ADRs

| ADR | Status |
|-----|--------|
| ADR-0014 | **Implementação** — gateway isolation |
| ADR-0015 | Authorship under AI — **verified** |
| **ADR-0033** — LLM provider selection and gateway contract | **New — required** |
| **ADR-0034** — Document ingestion orchestration boundaries | **New — likely** |

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | **None** for authorship rules |
| Application | **Moderate** — orchestration use cases |
| Infrastructure | **Major** — ai_gateway adapters, parser scaffolds |
| Presentation | **Moderate** — new ingestion trigger endpoints |

---

## Phase 6 — Observability

**Status:** Planned  
**Release:** `v1.5.0`

### Objectives

- Instrument request flow with structured logging, metrics, and tracing
- Attach observability at outer ring without polluting domain
- Enable operational debugging of auth and AI flows before production load

### Deliverables

- OpenTelemetry middleware on FastAPI
- Correlation IDs on every request
- HTTP metrics (latency, status, throughput)
- Use-case-level spans via port abstraction
- Extended health checks (liveness / readiness)
- [SPRINT_6_VALIDATION.md](SPRINT_6_VALIDATION.md) *(to create)*

### Dependencies

- Phase 4 auth (identity in trace context)
- Phase 5 AI (trace LLM calls through gateway)
- Phase 2 PostgreSQL (production-like staging)

### Risks

| Risk | Mitigation |
|------|------------|
| OTel imports in domain | Port-only emission |
| Metric cardinality explosion | Label discipline |
| Performance overhead | Sampling strategy |

### Definition of Done

- [ ] Trace ID present in all request logs
- [ ] Key use cases emit spans
- [ ] No observability SDK imports in domain
- [ ] Tag `v1.5.0`

### Expected ADRs

| ADR | Status |
|-----|--------|
| **ADR-0035** — Observability stack (OpenTelemetry, logging sink) | **New — required** |
| **ADR-0036** — Correlation and trace context propagation | **New — likely** |

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | **None** |
| Application | **Minor** — semantic signals via ports |
| Infrastructure | **Moderate** — exporters, logging sinks |
| Presentation | **Major** — middleware, health endpoints |

---

## Phase 7 — Production

**Status:** Planned  
**Release:** `v2.0.0`

### Objectives

- Harden platform for production deployment
- Implement async processing and message broker for long-running work
- Complete structural ADR Implementação (bootstrap, studio, architecture tests)
- Expose all 8 Project Brain use cases via REST
- Establish production deployment and rollback discipline

### Deliverables

- ADR-0019–0023 Implementação (`bootstrap/`, `config/`, `studio/`, `tests/architecture/`)
- Message broker adapter (Redis/RabbitMQ) + background workers
- Async job endpoints (`202 Accepted`, job status API)
- All Project Brain use cases on REST
- Production deployment guide + PostgreSQL runbook
- Documentation Gate Phase 2 (CI blocking)
- Quality Gates Phase 3–4 (architecture tests, coverage thresholds)
- Second BC pilot (one use case outside Project Brain)
- [SPRINT_7_VALIDATION.md](SPRINT_7_VALIDATION.md) or platform validation report

### Dependencies

- Phases 2–6 complete
- Remote repository + branch protection ([Release Guide v2.0](../REPOSITORY_RELEASE_GUIDE.md))
- Production infrastructure provisioned

### Risks

| Risk | Mitigation |
|------|------------|
| Structural ADR migration breaks CI | Dedicated cleanup sprint slice |
| Production without observability | Phase 6 precedes Phase 7 by design |
| Multi-BC scope creep | One pilot BC only in v2.0.0 |
| Breaking changes | SemVer major + migration guide |

### Definition of Done

- [ ] Staging deployment successful
- [ ] Background jobs operational for ingestion
- [ ] All quality gates blocking in CI
- [ ] Bootstrap replaces Phase 2 env-var interim
- [ ] Tag `v2.0.0`

### Expected ADRs

| ADR | Status |
|-----|--------|
| ADR-0019 | **Implementação** — studio rename |
| ADR-0020 | **Implementação** — shared kernel completion |
| ADR-0021 | Reference — NEXUS layout (pilot only) |
| ADR-0022 | **Implementação** — bootstrap + config |
| ADR-0023 | **Implementação** — architecture tests |
| **ADR-0037** — Message broker selection | **New — required** |
| **ADR-0038** — Production deployment topology | **New — required** |
| **ADR-0039** — Background job orchestration pattern | **New — likely** |

### Architecture impact

| Layer | Impact |
|-------|--------|
| Domain | **Minimal** — pilot BC only |
| Application | **Moderate** — task queue ports |
| Infrastructure | **Major** — broker, workers, deployment adapters |
| Presentation | **Major** — async endpoints, full REST surface |
| Platform | **Major** — bootstrap, config, studio rename |

---

## 2. Critical Path

```mermaid
flowchart TD
    P1[Phase 1 Foundation] --> P2[Phase 2 Persistence]
    P2 --> P3[Phase 3 Messaging]
    P3 --> P4[Phase 4 Authentication]
    P4 --> P5[Phase 5 AI Orchestration]
    P5 --> P6[Phase 6 Observability]
    P6 --> P7[Phase 7 Production]
```

**Mandatory sequence:** P1 → P2 → P3 → P4 → P5 → P6 → P7

**Hard dependencies:**

- Messaging requires Persistence (durable outbox / event log)
- Authentication before AI (accountable AI operations)
- AI before Production observability tuning (instrument real workloads)
- Observability before Production deployment

---

## 3. Parallel Tracks (non-blocking)

| Track | ADRs | Target |
|-------|------|--------|
| Architecture Release 1.0.0 | — | This sprint (`arch-v1.0.0`) |
| REST endpoint expansion | — | Phases 2–5 incremental |
| Documentation Gate CI blocking | — | Phase 2 close |
| Knowledge Model BC | ADR-0005, 0006 | Post v2.0.0 |
| NEXUS / ORION engines | ADR-0012, 0021 | Post v2.0.0 |

---

## 4. Governance per Phase

Every phase close requires:

1. **ADR Gate** — expected ADRs accepted before implementation
2. **CI Gate** — `make ci` green
3. **Documentation Gate** — `make docs-check` at sprint close
4. **Sprint validation report**
5. **Release Gate** — SemVer tag per [Release Guide](../REPOSITORY_RELEASE_GUIDE.md)

See [Architecture Quality Gates](ARCHITECTURE_QUALITY_GATES.md).

---

## 5. ADR Forecast (Phase 2–7)

| ADR | Phase | Topic |
|-----|-------|-------|
| ADR-0028 | 2 | Persistence technology |
| ADR-0029 | 3 | Event publication pattern |
| ADR-0030 | 3 | Transactional outbox (conditional) |
| ADR-0031 | 4 | Authentication provider |
| ADR-0032 | 4 | Authorization policy placement |
| ADR-0033 | 5 | LLM provider / gateway |
| ADR-0034 | 5 | Ingestion orchestration |
| ADR-0035 | 6 | Observability stack |
| ADR-0036 | 6 | Trace propagation |
| ADR-0037 | 7 | Message broker |
| ADR-0038 | 7 | Deployment topology |
| ADR-0039 | 7 | Background jobs |

*Existing ADRs 0019–0023 implement in Phase 7 unless pulled forward.*

---

## References

- [Roadmap Executive Summary](ROADMAP_EXECUTIVE_SUMMARY.md)
- [Sprint 2 Implementation Plan](SPRINT_2_IMPLEMENTATION_PLAN.md)
- [Implementation Readiness v4.0](IMPLEMENTATION_READINESS_REPORT.md)
- [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md)
- [API Architecture — Future Evolution](architecture/API_ARCHITECTURE.md#future-evolution)

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 2.0 | 2026-07-22 | Initial seven-phase roadmap |
| 2.1 | 2026-07-22 | Implementation era revision — Phase 3 Messaging; Expected ADRs per phase; standardized sections |
