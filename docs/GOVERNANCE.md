# PE AI Studio — Engineering Governance

## Document Metadata

| Field | Value |
|-------|-------|
| **Version** | 2.1 |
| **Status** | Active |
| **Architecture Version** | 1.0 |
| **Implementation Version** | Sprint 1.4 |
| **Related Sprint** | 1.4 |
| **Related ADRs** | ADR-0001, ADR-0019, ADR-0020, ADR-0024, ADR-0025, ADR-0026, ADR-0027 |
| **Owner** | Chief architect |
| **Last Reviewed** | 2026-07-22 |

**Date:** 2026-07-22  
**Audience:** Architects, senior engineers, technical leads, reviewers

This document is the **authoritative governance reference** for PE AI Studio. It defines documentation hierarchy, architectural change process, ownership, and quality gates. For architecture navigation, see the [Architecture Index](architecture/README.md).

---

## 1. Documentation Authority Hierarchy

When documents conflict, resolve in this order — **lower number wins**:

| Priority | Document | Role |
|----------|----------|------|
| 1 | [Constitution](00_Constitution.md) | Inviolable principles — never overridden |
| 2 | [Software Architecture Bible](Software_Architecture_Bible.md) | Architecture v1.0 specification (frozen) |
| 3 | [ADRs](../adr/README.md) | Accepted evolving decisions |
| 4 | [Layer Architecture](architecture/README.md#layer-architecture) | Implementation-layer reference |
| 5 | [C4 Model](c4/README.md) | Structural views (Levels 1–4) |
| 6 | [Sprint Validation](SPRINT_1.4_VALIDATION.md) | Current code implementation status |
| 7 | [Development Guide](../DEVELOPMENT.md) | Developer setup and commands |

**Rule:** [Governance](GOVERNANCE.md) defines *process and ownership*. It does not override technical decisions recorded in higher-priority documents.

Historical audit reports (`*_ARCHITECTURE_REVIEW.md`, `*_MIGRATION_REPORT.md`) are **snapshots** — not current governance unless superseded by an ADR.

---

## 2. Architecture Authority

| Document | Authority |
|----------|-----------|
| [Constitution](00_Constitution.md) | Product inviolables |
| [Software Architecture Bible](Software_Architecture_Bible.md) | Platform structure v1.0 |
| [ADR Index](../adr/README.md) | Decision registry (0001–0027) |
| [Architecture Index](architecture/README.md) | Architect landing page and layer docs |
| [C4 Model](c4/README.md) | System → code structural views |
| [PRD Index](04_PRD/README.md) | Bounded context behavior |

**Frozen boundary:** Architecture v1.0 (Bible). Changes to frozen boundaries require **CTO approval** and an **ADR**.

**Implementation truth:** [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) is authoritative for what is built today. Gate reports marked historical describe authorization records, not current repository state.

---

## 3. Conflict Resolution

```mermaid
flowchart TD
    conflict[Document conflict detected]
    hierarchy[Apply authority hierarchy §1]
    adrCheck{Resolved by existing ADR?}
    newAdr[Draft new ADR]
    syncDocs[Update affected T1 docs]
    conflict --> hierarchy --> adrCheck
    adrCheck -->|Yes| syncDocs
    adrCheck -->|No| newAdr --> syncDocs
```

| Step | Action |
|------|--------|
| 1 | Identify conflicting documents and hierarchy level |
| 2 | Higher-priority document prevails |
| 3 | If ADR clarifies the conflict, follow ADR |
| 4 | If no ADR exists, **RFC → Discussão → ADR** before implementation |
| 5 | Update layer docs and C4 when ADR is accepted |
| 6 | Never edit accepted ADR decision text — supersede with new ADR |

**Examples:**
- Constitution vs any doc → Constitution wins
- Bible vs layer doc → Bible wins unless ADR extends Bible
- ADR vs GOVERNANCE process note → ADR wins on technical decision; GOVERNANCE wins on process
- Sprint validation vs historical gate checklist → Sprint validation wins on code status

---

## 4. Architecture Ownership

| Concern | Owner | Gate |
|---------|-------|------|
| Constitution compliance | All engineers | Code review |
| Bible v1.0 frozen boundaries | CTO | ADR + CTO approval |
| New / changed ADRs | Engineering architecture | ADR acceptance before code |
| Layer architecture docs | Architecture team / ADR author | Same PR as ADR or follow-up |
| C4 structural views | Architecture team | Sprint close or ADR |
| Import boundaries | CI (`make import-lint`) | Every merge |
| Bounded context structure | BC owner + architect | Architecture review |

---

## 5. Documentation Ownership

| Document class | Owner | Update trigger |
|----------------|-------|----------------|
| Constitution, Bible | Product + architecture leadership | ADR + CTO approval only |
| ADRs | Decision author | RFC → acceptance workflow |
| Layer docs (`docs/architecture/`) | ADR author or tech lead | ADR acceptance; sprint close |
| C4 (`docs/c4/`) | Architect | Structural ADR or sprint close |
| GOVERNANCE (this doc) | Chief architect | Governance version bump |
| Sprint validation | Tech lead | Sprint close |
| DEVELOPMENT.md | Engineering | Tooling or setup change |
| Historical audits | — | **Do not update** — mark Historical |

---

## 6. ADR Governance

Full registry: [adr/README.md](../adr/README.md)

### Rules

1. **No architectural change without an ADR.**
2. **ADRs are immutable once accepted.** Supersession creates a new ADR referencing the old one.
3. **ADRs that modify frozen v1.0 boundaries require CTO approval.**
4. **Every ADR references** the Bible chapter(s) it affects.
5. **Numbering is append-only** — never renumber accepted ADRs.

### Key ADRs (governance-critical)

| ADR | Governs |
|-----|---------|
| [ADR-0001](../adr/0001-clean-architecture-layers.md) | Four-layer Clean Architecture |
| [ADR-0019](../adr/0019-platform-services-rename.md) | `src/studio/` replaces `src/platform/` |
| [ADR-0020](../adr/0020-shared-kernel-layer-structure.md) | Shared kernel without `contracts/` |
| [ADR-0024](../adr/0024-remove-shared-utils.md) | No `shared/utils/` |
| [ADR-0025](../adr/0025-presentation-layer.md) | Presentation Layer (`api/`) |
| [ADR-0026](../adr/0026-no-shared-contracts-layer.md) | No `shared/contracts/` |
| [ADR-0027](../adr/0027-repository-port-placement.md) | Ports in `domain/ports/` |

Reports: [ADR Registry Cleanup](ADR_REGISTRY_CLEANUP_REPORT.md) · [Port Location Decision](PORT_LOCATION_DECISION_REPORT.md)

---

## 7. Architecture Review Workflow

```mermaid
flowchart LR
    rfc[RFC Proposed]
    discuss[Discussao]
    adr[ADR Accepted]
    impl[Implementacao]
    review[Architecture Review]
    merge[Merge]
    rfc --> discuss --> adr --> impl --> review --> merge
```

| Phase | Artefact | Rule |
|-------|----------|------|
| **RFC** | `rfc/NNNN-*.md` | Proposes change; no production code |
| **Discussão** | Review comments, plans | Resolves open questions |
| **ADR** | `adr/NNNN-*.md` | **Accepted before implementation** |
| **Implementação** | Code, tests, docs | Same or follow-up PR |
| **Review** | PR + `make ci` | import-linter + tests required |

### Architecture review checklist (PR)

- [ ] ADR exists and is Accepted (or PR is docs-only for accepted ADR)
- [ ] Layer boundaries respected ([ADR-0001](../adr/0001-clean-architecture-layers.md))
- [ ] Ports in `domain/ports/` ([ADR-0027](../adr/0027-repository-port-placement.md))
- [ ] No forbidden packages (§10)
- [ ] `make ci` passes
- [ ] Affected layer docs updated if structure changed

**Planned gate:** `make architecture` per [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) — not yet in CI.

---

## 8. Documentation Review Workflow

Full freshness rules: [DOCUMENTATION_GOVERNANCE.md](DOCUMENTATION_GOVERNANCE.md). Implementation version registry: [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md).

| Event | Required documentation action |
|-------|------------------------------|
| ADR accepted | Update `adr/README.md`; add to affected layer doc Related ADRs |
| Code changes layer boundaries | Update relevant layer architecture doc in same PR |
| Sprint close | Update sprint validation report; review layer doc accuracy |
| New bounded context | Update C4 Level 4; add PRD reference |
| Historical audit | Mark **Historical** — do not treat as live rules |

**Anti-drift rule:** If a PR changes `src/` structure, ports, or public API, it **must** include updates to affected architecture documentation or be blocked at review.

---

## 9. Layer Ownership

### Terminology

| Layer (docs) | Folder | Owns |
|--------------|--------|------|
| **Presentation** | `api/` | HTTP, DTOs, composition root ([ADR-0025](../adr/0025-presentation-layer.md)) |
| **Application** | `application/` | Use cases, commands, queries, DTOs |
| **Domain** | `domain/` | Entities, VOs, events, services, **ports** |
| **Infrastructure** | `infrastructure/` | Adapters, repositories, external integrations |

**Dependency rule (mandatory):**

```
Presentation (api/) → Application → Domain ← Infrastructure
```

### Layer documentation

| Layer | Document | Owner |
|-------|----------|-------|
| Presentation | [API Architecture](architecture/API_ARCHITECTURE.md) | API / platform team |
| Application | [Application Architecture](architecture/APPLICATION_ARCHITECTURE.md) | Application team |
| Domain | [Domain Architecture](architecture/DOMAIN_ARCHITECTURE.md) | Domain team |
| Infrastructure | [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md) | Infrastructure team |
| Shared Kernel | Architecture Index §Future Shared Kernel | Pending dedicated doc |

Read order: Domain → Application → Infrastructure → API ([Architecture Index](architecture/README.md)).

---

## 10. Approved Structure

### Bounded context module

```
{module}/
├── domain/           # entities, value_objects, events, services, ports/
├── application/      # use_cases, commands, queries, dto/, services/
├── infrastructure/   # repositories, adapters, persistence
└── api/              # Presentation Layer (where HTTP applies)
```

### Shared kernel (target)

```
shared/
├── domain/           # Branded types, errors, events base
├── application/      # Shared abstractions (when needed)
└── infrastructure/   # Shared infra (when needed)
```

Per [ADR-0020](../adr/0020-shared-kernel-layer-structure.md). Legacy paths (`shared/di/`, `shared/typing/`) migrate to `bootstrap/` per [ADR-0022](../adr/0022-bootstrap-composition-root.md).

### Top-level `src/` containers

| Path | Role |
|------|------|
| `atlas/` | ATLAS engine bounded contexts |
| `design_critic/`, `nexus/`, `orion/`, `lumen/` | Cognitive / execution engines |
| `ai_gateway/` | Shared AI infrastructure |
| `shared/` | Shared kernel |
| `platform/` | Platform Services (**pending rename** to `studio/` per ADR-0019) |

Authoritative folder map: [C4 Level 4](c4/04-code-organization.md).

### Port placement

All repository and outbound port interfaces: **`{module}/domain/ports/`** ([ADR-0027](../adr/0027-repository-port-placement.md)).

---

## 11. Forbidden Packages

The following must **never** be created:

| Forbidden | Rationale |
|-----------|-----------|
| `shared/utils/`, `shared/common/`, `shared/helpers/`, `shared/misc/` | [ADR-0024](../adr/0024-remove-shared-utils.md) |
| `shared/contracts/` and all subpackages | [ADR-0026](../adr/0026-no-shared-contracts-layer.md) |
| Root-level `common/`, `helpers/`, `misc/` | Generic dump packages |

Every reusable module belongs to an explicit layer or bounded context. Relocation guidance: [ADR-0024](../adr/0024-remove-shared-utils.md).

---

## 12. Quality Gates

Before merge:

```bash
make ci    # ruff + mypy + pytest (142 tests) + import-linter
```

| Gate | Status |
|------|--------|
| `make ci` | **Active** — required every merge |
| `make docs-check` | **Active (Phase 1)** — local + sprint close; optional CI warning |
| `make architecture` | **Planned** — [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) |

---

## 13. Sprint Gates

| Gate | Document | Status |
|------|----------|--------|
| Sprint 0 foundation | [SPRINT_0_VALIDATION.md](SPRINT_0_VALIDATION.md) | Complete (historical baseline) |
| Sprint 1 authorization | [IMPLEMENTATION_READINESS_REPORT.md](IMPLEMENTATION_READINESS_REPORT.md) (v4.0 — historical gate + reconciled status; [Final Report](IMPLEMENTATION_READINESS_FINAL_REPORT.md)) | Approved (historical) |
| **Sprint 1.4 delivery** | [SPRINT_1.4_VALIDATION.md](SPRINT_1.4_VALIDATION.md) | **Complete — current** |
| Layer documentation | [Architecture Index](architecture/README.md) | Complete |
| ADR registry | [ADR Index](../adr/README.md) | 0001–0027 continuous |

**Note:** ADRs 0019–0023 record accepted Sprint 0 structural decisions; **Implementação is pending** for several (studio rename, bootstrap, architecture tests). Sprint validation reports describe code truth, not checklist aspirations.

---

## 14. Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial governance; ADR-0024 |
| 1.1 | 2026-07-22 | Sprint 1.4 gates |
| 2.0 | 2026-07-22 | Official governance authority — hierarchy, ownership, workflows; removed `shared/contracts/`; aligned with ADR registry 0001–0027 |
| 2.1 | 2026-07-22 | Documentation Freshness Phase 1 — link DOCUMENTATION_GOVERNANCE; `make docs-check` gate |
