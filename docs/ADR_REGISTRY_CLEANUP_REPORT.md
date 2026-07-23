# ADR Registry Cleanup Report (v2.0)

**Document type:** Architecture governance audit and remediation record  
**Date:** 2026-07-22  
**Scope:** Complete ADR registry (`adr/`) and cross-document ADR references  
**Status:** Remediation complete

---

## 1. Executive Summary

The ADR registry had a **numbering gap (0019–0023)**, a **semantic collision on ADR-0025**, and **broken references** to missing ADR-0020. Cleanup v2.0 restores the registry as the single authoritative source of architectural decisions without renumbering or modifying any accepted ADR history.

| Action | Count |
|--------|-------|
| Placeholder ADRs filed (retroactive, Accepted) | 5 (0019–0023) |
| New ADR for shared/contracts elimination | 1 (0026) |
| Accepted ADRs preserved unchanged | 20 (0001–0018, 0024, 0025) |
| Cross-reference corrections | 6 documents |
| Index updates | 3 (adr/README, Bible §29.4, Architecture Index) |

**ADR-0025** remains **exclusively** Presentation Layer Architecture. **ADR-0026** owns the no-`shared/contracts/` decision.

---

## 2. Pre-Cleanup Audit (Baseline)

### 2.1 Numbering sequence

| Range | Pre-cleanup state |
|-------|-------------------|
| 0001–0018 | Files present, Accepted |
| 0019–0023 | **Missing** — referenced as Accepted in IMPLEMENTATION_READINESS |
| 0024 | File present — Remove shared/utils |
| 0025 | File present — **Presentation Layer** (correct file) |
| 0026 | Unused |

### 2.2 Reserved numbers (Sprint 0 correction plan)

| ADR | Intended decision | Pre-cleanup |
|-----|-------------------|-------------|
| 0019 | `platform/` → `studio/` rename | Missing file |
| 0020 | Shared kernel structure (no contracts/) | Missing file; broken link in SHARED_CONTRACTS |
| 0021 | NEXUS `infrastructure/execution/` layout | Missing file |
| 0022 | Bootstrap + `config/*.yaml` | Missing file |
| 0023 | Scripts + architecture test suite | Missing file |

### 2.3 Duplicated meanings (semantic, not file duplication)

| Number | Conflict |
|--------|----------|
| **ADR-0025** | File: Presentation Layer. IMPLEMENTATION_READINESS D-03a: "eliminate shared/contracts/" |

**Resolution:** ADR-0026 assigned to shared/contracts elimination. ADR-0025 untouched.

### 2.4 Broken references

| Source | Broken target |
|--------|---------------|
| `SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md` | `adr/0020-shared-kernel-layer-structure.md` |
| `adr/0024-remove-shared-utils.md` (text) | ADR-0020 (file absent) |

### 2.5 Obsolete references

| Document | Obsolete claim |
|----------|----------------|
| IMPLEMENTATION_READINESS | ADR-0025 = no shared/contracts/ |
| SHARED_CONTRACTS review | "ADR-0025 recommended" for contracts |
| DEVELOPER_TOOLING review | "align with ADR-0025" for forbidden contracts path |
| ARCHITECTURE_REPORT §8 | "All 18 ADRs accepted" |

---

## 3. Remediation Actions

### 3.1 ADRs created

| File | Title | Status |
|------|-------|--------|
| [adr/0019-platform-services-rename.md](../adr/0019-platform-services-rename.md) | Platform Services Container Rename | Accepted |
| [adr/0020-shared-kernel-layer-structure.md](../adr/0020-shared-kernel-layer-structure.md) | Shared Kernel Layer Structure | Accepted |
| [adr/0021-nexus-execution-layout.md](../adr/0021-nexus-execution-layout.md) | NEXUS Execution Engine Layout | Accepted |
| [adr/0022-bootstrap-composition-root.md](../adr/0022-bootstrap-composition-root.md) | Bootstrap Composition Root and Environment Config | Accepted |
| [adr/0023-developer-tooling-architecture-tests.md](../adr/0023-developer-tooling-architecture-tests.md) | Developer Tooling and Architecture Test Suite | Accepted |
| [adr/0026-no-shared-contracts-layer.md](../adr/0026-no-shared-contracts-layer.md) | No shared/contracts Layer | Accepted |

All follow official template: Status, Context, Decision, Alternatives Considered, Consequences.

Placeholder ADRs 0019–0023 note **implementation status: pending** where code has not yet caught up.

### 3.2 ADRs not modified (immutable history)

- `adr/0001` through `adr/0018`
- `adr/0024-remove-shared-utils.md` — text unchanged; ADR-0020/0026 clarify port relocation row
- `adr/0025-presentation-layer.md` — Presentation Layer only

### 3.3 Index updates

| Document | Change |
|----------|--------|
| [adr/README.md](../adr/README.md) | Full index 0001–0026; history v1.2 |
| [Software Architecture Bible §29.4](Software_Architecture_Bible.md) | Added 0019–0026 |
| [Architecture Index](architecture/README.md) | Added ADR-0020, ADR-0026; governance rules cite ADR-0026 |

### 3.4 Cross-reference corrections

| Document | Correction |
|----------|------------|
| IMPLEMENTATION_READINESS_REPORT | ADR-0025 → ADR-0026 for shared/contracts; spec line includes 0019–0026 |
| SHARED_CONTRACTS_ARCHITECTURE_REVIEW | ADR-0020 Accepted; ADR-0025 → ADR-0026 |
| DEVELOPER_TOOLING_ARCHITECTURE_REVIEW | Forbidden path cites ADR-0026 |
| ARCHITECTURE_REPORT | ADR count 26; status line updated |

---

## 4. Post-Cleanup Registry

### Complete inventory (0001–0026)

| ADR | Title | Bible Ch. |
|-----|-------|-----------|
| 0001 | Clean Architecture Four-Layer Structure | 19 |
| 0002 | Cognitive Engine Boundaries | 7 |
| 0003 | Project Brain as Central Aggregate | 8 |
| 0004 | Studio Brain as Firm-Level Aggregate | 9 |
| 0005 | Knowledge Model as Domain Abstraction | 10 |
| 0006 | Knowledge Graph and Vector DB as Infrastructure | 10 |
| 0007 | Intent Engine Bounded Context | 12 |
| 0008 | Design Language Bounded Context | 13 |
| 0009 | Design Critic as Fifth Cognitive Engine | 14 |
| 0010 | Architectural Genome Split into Seven Domains | 15 |
| 0011 | Knowledge Repository Replaces Office Memory | 11 |
| 0012 | Execution Engine Adapter Pattern | 23–26 |
| 0013 | Event-Driven Inter-Engine Communication | 18 |
| 0014 | AI Gateway Isolation from Domain Layer | 22 |
| 0015 | Human Actors and Authorship Preservation | 17 |
| 0016 | Mandatory Workflow Pipeline with Gatekeeper | 16 |
| 0017 | Immutable Decisions and Append-Only Traceability | 28 |
| 0018 | Geometry References Instead of Domain Geometry | 8, 23 |
| 0019 | Platform Services Container Rename | 20 |
| 0020 | Shared Kernel Layer Structure | 20 |
| 0021 | NEXUS Execution Engine Layout | 23–26 |
| 0022 | Bootstrap Composition Root and Environment Config | 19, 20 |
| 0023 | Developer Tooling and Architecture Test Suite | 21 |
| 0024 | Remove shared/utils Package | 20 |
| 0025 | Presentation Layer Architecture | 19, 21 |
| 0026 | No shared/contracts Layer | 20, 21 |

**Continuous numbering:** 0001–0026 with no gaps, no duplicate files, no renumbering of accepted ADRs.

---

## 5. ADR-0025 Investigation

| Aspect | Finding |
|--------|---------|
| File on disk | `0025-presentation-layer.md` — Presentation Layer |
| Semantic conflict | IMPLEMENTATION_READINESS attributed contracts removal to 0025 |
| Action taken | **Preserve 0025** for Presentation; **create 0026** for contracts |
| ADR-0025 modified? | **No** |
| References to 0025 for Presentation | Unchanged (API Architecture, GOVERNANCE, layer docs) |

---

## 6. Traceability Matrix

| Decision cluster | ADR | Implementation in repo |
|------------------|-----|------------------------|
| Four-layer Clean Architecture | 0001 | Sprint 1.4 Project Brain |
| Presentation Layer (FastAPI) | 0025 | `atlas/project_brain/api/` |
| No shared/utils | 0024 | Never created |
| No shared/contracts | 0026 | Never created |
| Shared kernel structure | 0020 | Partial (`shared/domain/`) |
| Platform → studio rename | 0019 | **Pending** (`src/platform/` still exists) |
| NEXUS execution layout | 0021 | **Pending** |
| Bootstrap + config | 0022 | **Pending** |
| Architecture test suite | 0023 | **Pending** |

---

## 7. Remaining Documentation Debt (Out of Scope)

These items were **not** fixed in registry cleanup — separate documentation tasks:

| ID | Item |
|----|------|
| R-01 | GOVERNANCE.md still lists `shared/contracts/` as approved — Governance Alignment |
| R-02 | Bible Ch. 20.1 and C4 §4.8 still show `contracts/` tree |
| R-03 | ADR-0024 relocation table still lists `shared/contracts/` (immutable ADR — clarified by 0020/0026) |
| R-04 | Port location: code uses `application/ports/` vs ADR-0001 `domain/ports/` | **Resolved** — ADR-0027; code migrated |

---

## 8. Verification Checklist

- [x] ADR files 0001–0026 present (26 decisions + README)
- [x] No duplicate ADR numbers
- [x] No renumbering of accepted ADRs
- [x] ADR-0020 link resolves from SHARED_CONTRACTS review
- [x] ADR-0025 exclusively Presentation Layer
- [x] ADR-0026 owns shared/contracts elimination
- [x] adr/README.md index complete
- [x] Bible §29.4 index through 0026
- [x] Architecture Index updated
- [x] IMPLEMENTATION_READINESS contracts refs → ADR-0026

---

## 9. Document History

| Version | Date | Changes |
|---------|------|---------|
| 2.0 | 2026-07-22 | Registry cleanup executed — ADR-0019–0023, ADR-0026 filed; indexes and cross-refs updated |
