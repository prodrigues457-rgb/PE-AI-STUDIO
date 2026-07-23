# Shared Contracts Architecture Review

> **Historical snapshot (2026-07-22):** Pre-Sprint 1 architecture audit. `shared/contracts/` was never created in code. **Current status:** Project Brain is implemented through Sprint 1.4. See [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md).

**Document type:** Architectural audit (no code changes)  
**Project:** PE AI Studio  
**Scope:** Planned `src/shared/contracts/` package  
**Version:** 1.0  
**Date:** 2026-07-22  
**Reviewer:** Engineering (pre-Sprint 1 gate)  
**Final approval status:** **PENDING CTO REVIEW**

---

## Executive summary

The planned `src/shared/contracts/` package **does not exist in code today**. It appears only in Sprint 0 correction drafts, [GOVERNANCE.md](GOVERNANCE.md), and updated architecture documents. All six proposed subpackages (`ai/`, `events/`, `geometry/`, `logging/`, `repositories/`, `storage/`) are **empty placeholders** with **no interfaces, no consumers, and no implementations**.

Against DDD, Clean Architecture, Hexagonal Architecture, and the [Software Architecture Bible](Software_Architecture_Bible.md), **five of six subpackages are incorrectly placed or premature**. They duplicate responsibilities already assigned to bounded-context domain layers or to `ai_gateway/` and `bootstrap/`.

### Verdict

| Recommendation | Count |
|----------------|-------|
| **REMOVE** (do not create) | 4 subpackages: `ai/`, `geometry/`, `repositories/`, `storage/` |
| **MERGE / RELOCATE** | 1 subpackage: `events/` (overlaps `shared/domain/events/`) |
| **POSTPONE** | 1 subpackage: `logging/` (defer until a real consumer exists) |

**Proposed action:** **Eliminate `shared/contracts/` as a top-level layer** before Sprint 0 correction is implemented. Ports belong in bounded-context `domain/ports/` or in module-specific infrastructure (`ai_gateway/`, `bootstrap/`, `shared/infrastructure/`). The Shared Kernel should remain `shared/domain/` (+ minimal `shared/application/` and `shared/infrastructure/` when needed).

---

## Current structure

### As implemented (repository today)

```
src/shared/
├── __init__.py
├── domain/
│   ├── __init__.py
│   └── events/
│       └── __init__.py          # empty
├── di/                          # legacy — planned move to bootstrap/
├── infrastructure/logging/      # legacy — planned move to bootstrap/
└── typing/                      # legacy — planned supersede by domain/types/

shared/contracts/                # DOES NOT EXIST
```

### As planned (Sprint 0 correction draft)

```
src/shared/contracts/
├── ai/              # empty placeholder
├── events/          # empty placeholder — EventBus, EventPublisher ports
├── geometry/        # empty placeholder — GeometryExecutionPort
├── logging/         # empty placeholder — LoggerProtocol
├── repositories/    # empty placeholder — generic repository patterns
└── storage/         # empty placeholder — persistence, file, blob ports
```

### Planned overlap with `shared/domain/events/`

| Planned path | Planned content |
|--------------|-----------------|
| `shared/domain/events/base.py` | `DomainEvent` dataclass |
| `shared/domain/events/publisher.py` | `DomainEventPublisher` ABC |
| `shared/domain/events/subscriber.py` | `DomainEventHandler` ABC |
| `shared/contracts/events/` | `EventBus`, `EventPublisher` ports |

This creates **duplicate event-publishing abstractions** before any event bus exists.

---

## Analysis by subpackage

### 1. `shared/contracts/ai/`

| Question | Answer |
|----------|--------|
| **Why does it exist?** | Draft intent: centralize LLM, embedding, and prompt port interfaces. |
| **Consumers** | None today. Planned consumers: Knowledge Model, Intent Engine, Design Language, Design Critic infrastructure. |
| **Implementers** | Would be `ai_gateway/` (OpenAI adapters). |
| **Required today?** | **No.** Sprint 1 excludes AI entirely. |
| **Future sprint?** | Sprint 3+ per roadmap (AI extraction). |
| **Can it be eliminated?** | **Yes.** |
| **Premature abstraction?** | **Yes — and incorrectly owned.** |

**Architecture alignment:**

- Bible Ch. 22.4 and [ADR-0014](../adr/0014-ai-gateway-isolation.md) state explicitly:
  - `LLMClient`, `EmbeddingClient`, `PromptTemplate` are **infrastructure-level** protocols belonging to **`ai_gateway/`**, not the Shared Kernel.
  - Domain ports that *use* AI (`KnowledgeExtractor`, `IntentDecomposer`, `DesignLanguageInterpreter`, `CritiqueEvaluator`) belong in **each bounded context's `domain/ports/`**.

**Recommendation:** **REMOVE** `shared/contracts/ai/`.  
**MOVE** infrastructure AI protocols → `ai_gateway/` (e.g. `ai_gateway/llm/`, `ai_gateway/embeddings/`).  
**MOVE** domain AI ports → respective `atlas/*/domain/ports/`, `design_critic/domain/ports/`.

---

### 2. `shared/contracts/events/`

| Question | Answer |
|----------|--------|
| **Why does it exist?** | Draft intent: `EventBus`, `EventPublisher` infrastructure ports for [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md). |
| **Consumers** | All bounded contexts (publish/subscribe). None implemented. |
| **Implementers** | Planned: in-process bus (Phase 1), later message queue. |
| **Required today?** | **No.** Sprint 1 is Project Brain domain-only; no event bus wiring. |
| **Future sprint?** | Sprint 2–3 when cross-context handlers appear. |
| **Can it be eliminated?** | **As a separate contracts package — yes.** |
| **Premature abstraction?** | **Partially** — event bus is real, but placement is wrong. |

**Architectural smells:**

- **Duplicate responsibility** with `shared/domain/events/publisher.py` (`DomainEventPublisher`) and `subscriber.py` (`DomainEventHandler`).
- ADR-0013: *"The domain layer defines events. Infrastructure provides the bus."* The bus is **infrastructure**, not a shared-kernel contract folder parallel to domain.

**Recommendation:** **REMOVE** `shared/contracts/events/`.  
**MERGE / RELOCATE:**

| Concept | Target location |
|---------|-----------------|
| `DomainEvent`, handler ABCs | **KEEP** `shared/domain/events/` |
| `EventBus` port (when needed) | `shared/infrastructure/events/ports.py` or `platform/workflow/infrastructure/event_bus/port.py` |
| In-process implementation | `shared/infrastructure/events/in_process_bus.py` |

**POSTPONE** EventBus port until first cross-context subscriber (Sprint 2+).

---

### 3. `shared/contracts/geometry/`

| Question | Answer |
|----------|--------|
| **Why does it exist?** | Draft intent: host `GeometryExecutionPort` shared across engines. |
| **Consumers** | NEXUS application layer; Project Brain registers references. |
| **Implementers** | `nexus/infrastructure/execution/{rhino,revit,blender,unreal}/` |
| **Required today?** | **No.** Sprint 1 excludes geometry execution. |
| **Future sprint?** | Phase 11–12 (ORION/NEXUS). |
| **Can it be eliminated?** | **Yes — from Shared Kernel.** |
| **Premature abstraction?** | **Yes — wrong bounded context.** |

**Architecture alignment:**

- [ADR-0012](../adr/0012-execution-engine-adapter-pattern.md): `GeometryExecutionPort` is the **NEXUS** adapter port.
- C4 Level 4: `nexus/domain/ports/GeometryExecutionPort`; `orion/domain/ports/ParametricExecutionPort`.
- Bible Ch. 23.3: port is **engine-specific**, not firm-wide shared kernel.

**Recommendation:** **REMOVE** `shared/contracts/geometry/`.  
**MOVE** `GeometryExecutionPort` → `nexus/domain/ports/geometry_execution.py`.  
**MOVE** `ParametricExecutionPort` → `orion/domain/ports/parametric_execution.py`.

---

### 4. `shared/contracts/logging/`

| Question | Answer |
|----------|--------|
| **Why does it exist?** | Draft intent: `LoggerProtocol` so domain/application log without importing `bootstrap`. |
| **Consumers** | Potentially all layers. None defined. |
| **Implementers** | `bootstrap/logging.py` (stdlib logging wrapper). |
| **Required today?** | **No.** Domain layer should not depend on logging ports (Clean Architecture). |
| **Future sprint?** | Unclear — logging is composition-root concern. |
| **Can it be eliminated?** | **Yes for Shared Kernel.** |
| **Premature abstraction?** | **Yes.** |

**Architectural smells:**

- **Violation:** Domain importing a logging port couples pure logic to observability infrastructure.
- `bootstrap/logging.py` already provides `configure_logging()` and `get_logger()` at the composition root.

**Recommendation:** **REMOVE** `shared/contracts/logging/`. **POSTPONE** any logger port; if ever needed for infrastructure modules only, define `bootstrap/logging.py` protocols or use stdlib `logging.Logger` in infrastructure layers — **never in domain**.

---

### 5. `shared/contracts/repositories/`

| Question | Answer |
|----------|--------|
| **Why does it exist?** | Draft intent: generic repository port patterns (`Repository[T]`). |
| **Consumers** | None. |
| **Implementers** | Would be per-aggregate SQLite adapters. |
| **Required today?** | **No.** |
| **Future sprint?** | Sprint 2 (persistence). |
| **Can it be eliminated?** | **Yes.** |
| **Premature abstraction?** | **Yes — generic repository anti-pattern.** |

**Architecture alignment:**

- Bible Ch. 5.2: repositories are **named per aggregate** — `ProjectBrainRepository`, `KnowledgeStore`, `StudioBrainRepository`.
- C4: every BC defines ports under `{module}/domain/ports/`.
- DDD: a generic `Repository[T]` erases ubiquitous language and encourages god-interface persistence.

**Recommendation:** **REMOVE** `shared/contracts/repositories/` entirely.  
Define **specific** repository ports per aggregate when needed (Sprint 2):

- `atlas/project_brain/domain/ports/project_brain_repository.py`
- `atlas/knowledge_model/domain/ports/knowledge_store.py`
- etc.

---

### 6. `shared/contracts/storage/`

| Question | Answer |
|----------|--------|
| **Why does it exist?** | Draft intent: generic persistence, file, blob ports. |
| **Consumers** | Document ingestion, Knowledge Graph, Vector DB — none implemented. |
| **Implementers** | Would be SQLite, S3, local filesystem adapters. |
| **Required today?** | **No.** |
| **Future sprint?** | Sprint 2 (document ingestion). |
| **Can it be eliminated?** | **Yes — as generic shared contract.** |
| **Premature abstraction?** | **Yes — "storage" is too broad.** |

**Architectural smells:**

- **Generic contract** — duplicates [ADR-0005](../adr/0005-knowledge-model-domain-abstraction.md) `KnowledgeStore` / `KnowledgeQuery` / `KnowledgeIndexer`.
- File/blob storage for documents belongs to **Project Brain** or **Knowledge Model** domain ports when ingestion is designed — not a shared catch-all.

**Recommendation:** **REMOVE** `shared/contracts/storage/`.  
**POSTPONE** specific ports to owning contexts:

| Need | Owner | Sprint |
|------|-------|--------|
| Project aggregate persistence | `ProjectBrainRepository` | Sprint 2 |
| Knowledge graph/vector | `KnowledgeStore`, `KnowledgeQuery` | Sprint 2–3 |
| Raw file/blob storage | `DocumentStoragePort` in `atlas/project_brain/domain/ports/` | Sprint 2 (when ingestion PRD is implemented) |

---

## Interface-level review (planned vs Bible)

No interfaces exist in code. The table below maps **planned** shared contracts to architectural ownership:

| Planned interface (draft) | Real consumer? | Expected impl? | Belongs in Shared Kernel? | Correct owner | Action |
|---------------------------|----------------|------------------|---------------------------|---------------|--------|
| `LLMClient` | Future | `ai_gateway` | **No** | `ai_gateway/` | REMOVE from shared |
| `EmbeddingClient` | Future | `ai_gateway` | **No** | `ai_gateway/` | REMOVE from shared |
| `KnowledgeExtractor` | Future | atlas infra | **No** | `atlas/knowledge_model/domain/ports/` | MOVE |
| `EventBus` | Future | shared/platform infra | **Maybe** (infra port) | `shared/infrastructure/events/` | MERGE / POSTPONE |
| `EventPublisher` | — | — | **No** | Duplicate of `DomainEventPublisher` | REMOVE |
| `GeometryExecutionPort` | Future | nexus adapters | **No** | `nexus/domain/ports/` | MOVE |
| `ParametricExecutionPort` | Future | orion adapters | **No** | `orion/domain/ports/` | MOVE |
| `LoggerProtocol` | None | bootstrap | **No** | Not in domain; bootstrap if needed | REMOVE |
| `Repository[T]` | None | — | **No** | Per-aggregate ports | REMOVE |
| `BlobStoragePort` (implied) | Future | project brain infra | **No** | `atlas/project_brain/domain/ports/` | POSTPONE |

---

## Architectural smells detected

| Smell | Location | Severity |
|-------|----------|----------|
| **Empty placeholder packages** | All six `contracts/*` subpackages | High — creates false sense of progress |
| **Premature abstraction** | `ai/`, `geometry/`, `repositories/`, `storage/` | High |
| **Generic contracts** | `repositories/`, `storage/` | High |
| **Duplicate event publishing** | `domain/events/publisher` vs `contracts/events` | Medium |
| **Incorrect ownership** | `geometry/` in shared vs NEXUS | High |
| **AI ports in Shared Kernel** | `contracts/ai/` vs ADR-0014 | High |
| **Logging port in domain path** | `contracts/logging/` | Medium |
| **Second generic layer** | `contracts/` parallel to `domain/` | Medium — risks becoming new `utils/` |

---

## Shared Kernel minimality check

**DDD Shared Kernel rule:** Only concepts with **identical meaning and behavior** across multiple bounded contexts belong in the kernel.

| Artifact | Shared by 3+ contexts with same semantics? | Verdict |
|----------|--------------------------------------------|---------|
| `DomainEvent` base | Yes — all contexts emit events | **KEEP** in `shared/domain/events/` |
| Branded IDs (`ProjectId`, etc.) | Yes | **KEEP** in `shared/domain/types/` |
| Domain errors (future) | Likely yes | **KEEP** `shared/domain/errors/` |
| `GeometryExecutionPort` | No — NEXUS only | **REMOVE** from shared |
| `LLMClient` | No — infrastructure module | **REMOVE** from shared |
| Generic `Repository[T]` | No — anti-pattern | **REMOVE** |
| `EventBus` | Yes — but infrastructure, not domain contract | **Infrastructure**, not `contracts/` |

**Conclusion:** The planned `shared/contracts/` layer **fails minimality**. It would grow into a port dumping ground — the same failure mode as the removed `shared/utils/` ([ADR-0024](../adr/0024-remove-shared-utils.md)).

---

## Risks

| Risk | If `shared/contracts/` is kept | Mitigation |
|------|-------------------------------|------------|
| Port dumping ground | Teams add interfaces without BC ownership | Remove layer; enforce ADR |
| Bible/C4 drift | Docs already put ports in BC `domain/ports/` | Align docs + Sprint 0 plan |
| Duplicate event APIs | Publishers in two packages | Single model in `domain/events/` |
| Sprint 1 scope creep | Empty packages imply work done | Don't create until port is needed |
| import-linter confusion | Unclear whether domain may import `shared/contracts` | Ports live in domain of each BC |
| Test burden | Mock six empty packages | Eliminate placeholders |

---

## Recommendations summary

| Subpackage | Action | Rationale |
|------------|--------|-----------|
| `contracts/ai/` | **REMOVE** | ADR-0014: AI infra → `ai_gateway/`; domain AI ports → each BC |
| `contracts/events/` | **MERGE / REMOVE** | Overlap with `domain/events/`; bus → `shared/infrastructure/` when needed |
| `contracts/geometry/` | **REMOVE** | ADR-0012: `GeometryExecutionPort` → `nexus/domain/ports/` |
| `contracts/logging/` | **REMOVE** | Domain must not log via ports; bootstrap owns logging |
| `contracts/repositories/` | **REMOVE** | Per-aggregate repositories per DDD |
| `contracts/storage/` | **REMOVE** | Too generic; `KnowledgeStore` etc. in owning BC |
| **`shared/contracts/` (entire layer)** | **REMOVE** | No remaining subpackages justify the layer |

---

## Proposed final structure

```
src/shared/
├── domain/
│   ├── events/           # DomainEvent, DomainEventPublisher, DomainEventHandler
│   ├── errors/           # Shared domain exceptions (when needed)
│   └── types/            # ProjectId, DecisionId, DocumentId, GeometryId, ActorId
├── application/          # Empty until a genuine cross-BC application abstraction exists
└── infrastructure/       # Cross-cutting infra (EventBus impl — Sprint 2+)
                            # NOT a separate "contracts" layer

src/ai_gateway/           # LLMClient, EmbeddingClient (infra protocols)
src/nexus/domain/ports/   # GeometryExecutionPort
src/orion/domain/ports/   # ParametricExecutionPort
src/atlas/*/domain/ports/ # All ATLAS domain ports (Repository, KnowledgeStore, …)
src/bootstrap/            # Logging implementation, DI, settings
```

**Rule (extends ADR-0024):** No `shared/contracts/`, `shared/utils/`, `shared/common/`, or generic port folders. Every port file lives in the **owning bounded context's domain layer** or in **module infrastructure** (`ai_gateway`, `bootstrap`, `shared/infrastructure`).

---

## Migration plan

**Code migration:** None required — `shared/contracts/` was never created.

**Documentation migration (recommended before Sprint 0 correction Implementação):**

| Document | Change |
|----------|--------|
| [GOVERNANCE.md](GOVERNANCE.md) | Remove `contracts/` from approved shared tree; add port placement rules |
| [Software_Architecture_Bible.md](Software_Architecture_Bible.md) | Ch. 20: remove `contracts/`; add §20.5 Port Placement Rules |
| [c4/04-code-organization.md](c4/04-code-organization.md) | §4.8: update Shared Kernel diagram |
| [ARCHITECTURE_REPORT.md](ARCHITECTURE_REPORT.md) | §7.1: remove `contracts/*` row |
| Sprint 0 correction plan | Remove all `shared/contracts/*` scaffold tasks |
| [ADR-0020](../adr/0020-shared-kernel-layer-structure.md) | Accepted — supersedes draft that included `contracts/` |

**New ADR recommended:**

| ADR | Title | Decision |
|-----|-------|----------|
| ADR-0026 | No shared/contracts Layer | Ports owned by BC domain or module infrastructure; eliminate `shared/contracts/` |

**Sprint 0 correction checklist update:**

- Do **not** create `src/shared/contracts/` or any subpackages.
- Add forbidden-path check: `src/shared/contracts/` (alongside `src/shared/utils/`).
- Update `scripts/check_architecture.py` / `tests/architecture/test_layers.py` when implemented.

---

## Validation performed

| Check | Result |
|-------|--------|
| `src/shared/contracts/` exists | **No** |
| Python imports of `shared.contracts` | **None** |
| Interfaces defined | **None** |
| Source code modified for this review | **No** (audit only) |

Existing CI (`make ci`) unchanged — no code impact from this review.

---

## Final approval status

| Item | Status |
|------|--------|
| Architectural audit complete | **Yes** |
| Code changes required | **No** (prevent creation instead) |
| Documentation updates recommended | **Yes** (see Migration plan) |
| ADR-0026 recommended | **Yes** |
| **CTO approval to remove `shared/contracts/` from architecture** | **PENDING** |
| **Proceed to Sprint 0 correction without `contracts/`** | **Blocked until approved** |
| **Proceed to Sprint 1** | **Blocked until Sprint 0 + this decision approved** |

---

## References

- [Software Architecture Bible](Software_Architecture_Bible.md) — Ch. 5, 10, 19, 20, 21, 22, 23
- [ADR-0001](../adr/0001-clean-architecture-layers.md) — Clean Architecture layers
- [ADR-0005](../adr/0005-knowledge-model-domain-abstraction.md) — Knowledge ports in domain
- [ADR-0012](../adr/0012-execution-engine-adapter-pattern.md) — Geometry/Parametric ports
- [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) — Event bus
- [ADR-0014](../adr/0014-ai-gateway-isolation.md) — AI Gateway isolation
- [ADR-0024](../adr/0024-remove-shared-utils.md) — No generic dump packages
- [C4 Level 4](c4/04-code-organization.md) — Port locations per BC
- [IMPLEMENTATION_READINESS_REPORT.md](IMPLEMENTATION_READINESS_REPORT.md) — Sprint 1 scope

---

## Document history

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial architectural audit pre-Sprint 1 |

---

**Approval**

| Role | Decision | Name | Date |
|------|----------|------|------|
| CTO | ☐ Approve remove `shared/contracts/` | | |
| CTO | ☐ Revise (retain subpackages: _______) | | |
| Engineering Lead | Audit complete | | 2026-07-22 |
