# Architecture Documentation

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 2.2 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0001, ADR-0003, ADR-0013, ADR-0015, ADR-0017, ADR-0018, ADR-0020, ADR-0024, ADR-0025, ADR-0026, ADR-0027 |
| **Owner** | Architecture team |
| **Last Reviewed** | 2026-07-22 |

**Document type:** Official architecture navigation index  
**Audience:** Architects, senior engineers, technical leads

This is the **landing page for every architect** working on PE AI Studio. Start here to navigate authority documents, layer references, structural views, decisions, and implementation status.

---

## How to read this documentation

Architecture knowledge is organized in layers of authority. When documents conflict, resolve in this order:

```
1. Constitution          → inviolable principles (never overridden)
2. Architecture Bible    → frozen v1.0 specification
3. ADRs                  → evolving decisions that extend or refine the Bible
4. Layer architecture    → implementation-layer reference (this folder)
5. C4 Model              → structural zoom levels
6. Sprint validation     → current implementation status
```

**Rule:** No architectural change without an ADR. See [Architecture Governance](#architecture-governance). Documentation freshness: [DOCUMENTATION_GOVERNANCE.md](../DOCUMENTATION_GOVERNANCE.md).

---

## Documentation freshness

| Document | Purpose |
|----------|---------|
| [Documentation Governance](../DOCUMENTATION_GOVERNANCE.md) | Metadata standard, review workflows, Documentation Gate |
| [Implementation Version](../IMPLEMENTATION_VERSION.md) | Single source of truth for sprint / implementation version |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml) | Tier-1 document list for `make docs-check` |

```bash
make docs-check    # Phase 1 — local + sprint close (optional CI warning)
```

---

## Current implementation status

| Metric | Value |
|--------|-------|
| **Sprint** | 1.4 complete |
| **Bounded context implemented** | Project Brain (`atlas/project_brain/`) |
| **Layers implemented** | Domain, Application, Infrastructure, Presentation |
| **Tests** | 142 passing (`make ci`) |
| **Next sprint** | 2 — persistent repository (SQLite / PostgreSQL) |

Authoritative status: [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md)

---

## Constitution

The five inviolable principles governing every architectural and implementation decision.

| Document | Purpose |
|----------|---------|
| [Constitution](../00_Constitution.md) | Knowledge before geometry; human authorship; traceability; execution engines subordinate; AI assists never replaces |

All layers, engines, and ADRs must comply. No exception without CTO approval.

**Related:** [Vision](../01_Vision.md) · [Product Principles](../02_Product_Principles.md) · [Technical Blueprint](../03_Technical_Blueprint.md)

---

## Software Architecture Bible

The single source of truth for Architecture v1.0 — frozen, CTO-approved.

| Document | Purpose |
|----------|---------|
| [Software Architecture Bible](../Software_Architecture_Bible.md) | 30 chapters: domain model, engines, Clean Architecture, folder organization, dependency rules, roadmap |

The Bible describes **what the platform is** and **how it is structured**. It contains no production code. Layer architecture documents in this folder describe **how Sprint 1.4 implements** the Bible for Project Brain.

**Key chapters for implementers:**

| Chapter | Topic |
|---------|-------|
| Ch. 8 | Project Brain |
| Ch. 19 | Clean Architecture |
| Ch. 20 | Folder Organization |
| Ch. 21 | Dependency Rules |

---

## C4 Model

Structural views at four zoom levels — from system context to code organization.

| Level | Document | Audience |
|-------|----------|----------|
| Index | [C4 Model](../c4/README.md) | Everyone |
| 1 — System Context | [01-system-context.md](../c4/01-system-context.md) | Everyone |
| 2 — Containers | [02-containers.md](../c4/02-containers.md) | Architects, DevOps |
| 3 — Components | [03-components.md](../c4/03-components.md) | Developers |
| 4 — Code Organization | [04-code-organization.md](../c4/04-code-organization.md) | Implementers |

Level 4 reflects Sprint 1.4: Project Brain fully implemented; other bounded contexts scaffold-only.

---

## Architecture Decision Records (ADRs)

The mechanism for evolving Architecture v1.0 beyond the Bible.

| Document | Purpose |
|----------|---------|
| [ADR Index](../../adr/README.md) | All accepted ADRs with Bible chapter mapping |

### ADRs governing the implemented stack

| ADR | Decision |
|-----|----------|
| [ADR-0001](../../adr/0001-clean-architecture-layers.md) | Four-layer Clean Architecture |
| [ADR-0003](../../adr/0003-project-brain-central-aggregate.md) | Project Brain as central aggregate |
| [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md) | Event-driven inter-engine communication |
| [ADR-0015](../../adr/0015-human-actors-authorship-preservation.md) | Human authorship preservation |
| [ADR-0017](../../adr/0017-immutable-decisions-traceability.md) | Immutable decisions |
| [ADR-0018](../../adr/0018-geometry-references-not-domain-geometry.md) | Geometry references, not geometry |
| [ADR-0020](../../adr/0020-shared-kernel-layer-structure.md) | Shared kernel layer structure |
| [ADR-0024](../../adr/0024-remove-shared-utils.md) | No shared/utils package |
| [ADR-0025](../../adr/0025-presentation-layer.md) | Presentation Layer rules |
| [ADR-0026](../../adr/0026-no-shared-contracts-layer.md) | No shared/contracts layer |
| [ADR-0027](../../adr/0027-repository-port-placement.md) | Repository ports in domain/ports/ |

**Process:** RFC → Discussão → ADR → Implementação

---

## Layer Architecture

Official reference documents for each Clean Architecture layer within Project Brain. Read in dependency order when onboarding.

```
Presentation  →  Application  →  Domain  ←  Infrastructure
```

| Layer | Document | Status |
|-------|----------|--------|
| **Presentation** | [API Architecture](API_ARCHITECTURE.md) | Complete |
| **Application** | [Application Architecture](APPLICATION_ARCHITECTURE.md) | Complete |
| **Domain** | [Domain Architecture](DOMAIN_ARCHITECTURE.md) | Complete |
| **Infrastructure** | [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) | Complete |

### Quick layer guide

| Layer | Answers | Must never |
|-------|---------|------------|
| Presentation | *How does the outside world talk to Project Brain?* | Business rules, persistence, entity serialization |
| Application | *What operation is requested, in what order?* | HTTP, invariant logic, adapter construction |
| Domain | *What is true about a project?* | Frameworks, databases, external APIs |
| Infrastructure | *How are port contracts fulfilled?* | Business rules, HTTP, use case orchestration |

Cross-cutting topics covered across layer docs: DTO isolation, composition root, dependency injection, error mapping, non-goals, design principles, future evolution.

---

## Future Shared Kernel

The shared kernel (`src/shared/`) provides cross-cutting domain primitives used by all bounded contexts. No dedicated layer architecture document exists yet — the Bible and ADRs govern.

| Package | Purpose | Status |
|---------|---------|--------|
| `shared/domain/` | Branded types, errors, events base, `AggregateRoot` | Implemented |
| `shared/di/` | Lightweight dependency injection container | Implemented |
| `shared/infrastructure/` | Shared infrastructure (logging) | Partial |

### Governance rules

| Rule | ADR / source |
|------|--------------|
| No `shared/utils/`, `shared/common/`, `shared/helpers/` | [ADR-0024](../../adr/0024-remove-shared-utils.md) |
| No `shared/contracts/` top-level layer | [ADR-0026](../../adr/0026-no-shared-contracts-layer.md) |
| Ports belong to bounded contexts | [ADR-0027](../../adr/0027-repository-port-placement.md) |

**Planned:** Dedicated Shared Kernel architecture document when bootstrap/config Implementação completes. See [GOVERNANCE.md](../GOVERNANCE.md) §10 approved structure.

---

## Repository Structure

How the codebase maps to architecture — folders, modules, and dependency boundaries.

| Document | Purpose |
|----------|---------|
| [C4 Level 4 — Code Organization](../c4/04-code-organization.md) | Container → folder → module mapping |
| [Software Architecture Bible — Ch. 20](../Software_Architecture_Bible.md) | Repository layout specification |
| [Architecture Report](../ARCHITECTURE_REPORT.md) | Documentation inventory and implementation status |
| [DEVELOPMENT.md](../../DEVELOPMENT.md) | Developer setup and project tree |

### Implemented module (Sprint 1.4)

```
src/atlas/project_brain/
├── domain/           # Aggregate, entities, value objects, events, services, ports
├── application/      # Commands, queries, use cases, DTOs
├── infrastructure/   # InMemoryProjectBrainRepository
└── api/              # FastAPI, composition root, OpenAPI
```

All other bounded contexts under `src/` retain layer scaffolds only.

---

## Sprint Documentation

Validation reports and gate documents tracking implementation progress.

| Sprint | Document | Status | Scope |
|--------|----------|--------|-------|
| **0** | [Sprint 0 Validation](../SPRINT_0_VALIDATION.md) | Complete | Engineering foundation |
| **1 gate** | [Implementation Readiness](../IMPLEMENTATION_READINESS_REPORT.md) (v4.0 reconciled) | Approved (historical) + reconciled status | Sprint 1 authorization; see [Final Report](../IMPLEMENTATION_READINESS_FINAL_REPORT.md) |
| **1.4** | [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md) | Complete | Project Brain four-layer stack |

### Architecture audit reports (historical)

| Document | Purpose |
|----------|---------|
| [Shared Contracts Architecture Review](../SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md) | Pre-Sprint-1 audit — eliminate shared/contracts/ |
| [Developer Tooling Architecture Review](../DEVELOPER_TOOLING_ARCHITECTURE_REVIEW.md) | Pre-Sprint-1 tooling audit |
| [Shared Utils Migration Report](../SHARED_UTILS_MIGRATION_REPORT.md) | ADR-0024 migration record |

### Future sprint roadmap

Documented in [API Architecture — Future Evolution](API_ARCHITECTURE.md#future-evolution):

| Sprint | Capability |
|--------|------------|
| 2 | Persistent repository (SQLite / PostgreSQL) |
| 3 | Domain event bus |
| 4 | Authentication / authorization |
| 5 | Observability |
| 6 | Background jobs / async processing |

---

## Architecture Governance

How architectural change is proposed, reviewed, accepted, and implemented.

| Document | Purpose |
|----------|---------|
| [Governance](../GOVERNANCE.md) | RFC → Discussão → ADR → Implementação; authority hierarchy; ownership |
| [ADR Index](../../adr/README.md) | Decision registry and rules |
| [PRD Index](../04_PRD/README.md) | Product requirements per bounded context |

### Quality gates

```bash
make ci          # lint + typecheck + 142 tests + import-linter
```

### Sprint gates

| Gate | Document |
|------|----------|
| Sprint 0 complete | [SPRINT_0_VALIDATION.md](../SPRINT_0_VALIDATION.md) |
| Sprint 1.4 complete | [SPRINT_1.4_VALIDATION.md](../SPRINT_1.4_VALIDATION.md) |
| Layer documentation | This index |
| All four layers | [API](API_ARCHITECTURE.md) · [Application](APPLICATION_ARCHITECTURE.md) · [Domain](DOMAIN_ARCHITECTURE.md) · [Infrastructure](INFRASTRUCTURE_ARCHITECTURE.md) |

**Frozen boundary:** Architecture v1.0 (Bible). Changes to frozen boundaries require CTO approval and an ADR.

---

## Product Requirements

Bounded context behavior specifications — constrained by Constitution and Bible.

| Document | Purpose |
|----------|---------|
| [PRD Index](../04_PRD/README.md) | All product requirement documents |
| [PRD-001 Project Brain](../04_PRD/PRD_001_Project_Brain.md) | Primary driver for implemented stack |

---

## Recommended reading paths

### New architect — full orientation

1. [Constitution](../00_Constitution.md)
2. [Software Architecture Bible](../Software_Architecture_Bible.md) — Ch. 8, 19, 20, 21
3. [C4 Model](../c4/README.md) — all four levels
4. Layer docs in order: [Domain](DOMAIN_ARCHITECTURE.md) → [Application](APPLICATION_ARCHITECTURE.md) → [Infrastructure](INFRASTRUCTURE_ARCHITECTURE.md) → [API](API_ARCHITECTURE.md)
5. [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md)

### Implementing a new endpoint

1. [API Architecture](API_ARCHITECTURE.md) — Non-goals, DTO isolation, thin controllers
2. [Application Architecture](APPLICATION_ARCHITECTURE.md) — use case pattern
3. [ADR-0025](../../adr/0025-presentation-layer.md) — Presentation Layer rules

### Proposing an architectural change

1. [Governance](../GOVERNANCE.md) — RFC → ADR process
2. [ADR Index](../../adr/README.md) — check for existing decisions
3. Draft ADR before any implementation

### Sprint 2 — persistence

1. [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) — adapter pattern
2. [API Architecture — Sprint 2](API_ARCHITECTURE.md#sprint-2--persistent-repository)
3. [Application Architecture — Ports](APPLICATION_ARCHITECTURE.md#ports)

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial index (Presentation only) |
| 1.1 | 2026-07-22 | Added Domain, Application, Infrastructure layer docs |
| 2.0 | 2026-07-22 | Official architect landing page — full navigation |
| 2.1 | 2026-07-22 | Governance v2.0 cross-links |
| 2.2 | 2026-07-22 | Documentation Freshness Phase 1 — metadata + docs-check |
