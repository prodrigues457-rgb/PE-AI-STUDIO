# Repository Port Location Decision Report

**Document type:** Architecture decision record and remediation summary  
**Date:** 2026-07-22  
**Decision:** Canonical location is `{bounded_context}/domain/ports/`  
**ADR:** [ADR-0027](../adr/0027-repository-port-placement.md)

---

## 1. Executive Summary

After evaluating DDD, Clean Architecture, Hexagonal Architecture, the Dependency Rule, and Sprint 1.4 implementation, **repository ports belong in the domain layer** at `domain/ports/`.

Sprint 1.4 incorrectly placed `ProjectBrainRepository` in `application/ports/`. **Implementation was migrated** to `domain/ports/`. Documentation was synchronized. **[ADR-0027](../adr/0027-repository-port-placement.md)** formalizes the decision for all bounded contexts.

---

## 2. Canonical Decision

**ONE location: `{module}/domain/ports/`**

| Layer | Role regarding ports |
|-------|---------------------|
| **Domain** | Defines port interfaces (`Protocol`) |
| **Application** | Imports and consumes ports; never defines them |
| **Infrastructure** | Implements ports; imports from `domain/` only |
| **Presentation** | Composition root only; type hints for DI wiring |

---

## 3. Evaluation Matrix

### DDD

| Criterion | `domain/ports/` | `application/ports/` |
|-----------|-----------------|----------------------|
| Repository as domain concept | Repository mediates aggregate persistence in domain language | Treats persistence as application detail |
| Ubiquitous language | Port methods on domain types (`ProjectBrain`, `ProjectId`) | Same signatures, wrong ownership |
| BC ownership | Port is part of bounded context model boundary | Port owned by orchestration layer |

**Verdict:** Domain layer (Evans/Vernon convention).

### Clean Architecture

[ADR-0001](../adr/0001-clean-architecture-layers.md): Domain contains "port interfaces"; Infrastructure "implements domain ports". Bible §19.4: "repository interfaces defined in the domain layer."

**Verdict:** `domain/ports/`.

### Hexagonal Architecture

Outbound/driven ports (persistence, messaging) are defined by the application core — mapped to `domain/ports/` in PE AI Studio's four-layer structure.

**Verdict:** `domain/ports/`.

### Dependency Rule

```
Presentation → Application → Domain ← Infrastructure
```

| Placement | Infrastructure imports | Compliant? |
|-----------|------------------------|------------|
| `domain/ports/` | `domain/` | Yes |
| `application/ports/` | `application/` (documented in INFRASTRUCTURE_ARCHITECTURE pre-fix) | No |

**Verdict:** `domain/ports/`.

### Current project implementation (pre-migration)

- **Code:** `application/ports/project_brain_repository.py` (14 import sites)
- **C4 scaffolds** (other BCs): `domain/ports/`
- **Layer docs:** Reconciliation footnotes acknowledging drift

**Verdict:** Implementation was wrong; documentation (Bible, ADR-0001, C4 intent) was right.

### Future scalability

| Concern | `domain/ports/` | `application/ports/` |
|---------|-----------------|----------------------|
| New BCs (Knowledge Model, NEXUS) | Same pattern as C4 scaffolds | Split convention across modules |
| New port types (event publisher, storage) | One folder per BC | Ambiguous ownership |
| import-linter enforcement | `infra → domain` only | Requires `infra → application` exception |

**Verdict:** `domain/ports/` scales uniformly.

---

## 4. Rejected Alternative

**`application/ports/`** — rejected because:

1. Contradicts ADR-0001 without superseding ADR
2. Pressures `infrastructure → application` dependency
3. Splits convention (Project Brain vs other BC C4 scaffolds)
4. Repository contract is entirely domain-typed — no application-specific shaping

---

## 5. Migration Executed

### Code changes

| Action | Detail |
|--------|--------|
| Created | `src/atlas/project_brain/domain/ports/__init__.py` |
| Created | `src/atlas/project_brain/domain/ports/project_brain_repository.py` |
| Removed | `src/atlas/project_brain/application/ports/` |
| Updated | 14 import paths: `application.ports` → `domain.ports` |

### Documentation updates

| Document | Change |
|----------|--------|
| [adr/0027-repository-port-placement.md](../adr/0027-repository-port-placement.md) | **Created** — canonical decision |
| [adr/README.md](../adr/README.md) | Index ADR-0027 |
| [Software Architecture Bible §29.4](Software_Architecture_Bible.md) | ADR-0027 entry |
| [Architecture Index](architecture/README.md) | ADR-0027; folder tree |
| [DOMAIN_ARCHITECTURE.md](architecture/DOMAIN_ARCHITECTURE.md) | Ports section rewritten |
| [APPLICATION_ARCHITECTURE.md](architecture/APPLICATION_ARCHITECTURE.md) | Removed application/ports; dependency table |
| [INFRASTRUCTURE_ARCHITECTURE.md](architecture/INFRASTRUCTURE_ARCHITECTURE.md) | infra → domain only |
| [API_ARCHITECTURE.md](architecture/API_ARCHITECTURE.md) | Related ADR-0027 |
| [c4/04-code-organization.md](c4/04-code-organization.md) | project_brain ports under domain |
| [DEVELOPMENT.md](../DEVELOPMENT.md) | Project Brain tree |
| [SPRINT_0_VALIDATION.md](SPRINT_0_VALIDATION.md) | Reconciliation note |

---

## 6. Rule for Future Ports

All outbound port interfaces — repository, integration, event publisher — are filed under `{bounded_context}/domain/ports/` unless an ADR explicitly assigns a module-infrastructure location (`ai_gateway/`, `bootstrap/`).

---

## 7. Verification

- [x] ADR-0027 filed and indexed
- [x] Code migrated to `domain/ports/`
- [x] Layer documentation synchronized
- [x] C4 Level 4 project_brain diagram updated
- [x] No remaining `application/ports/` references in code
- [x] CI (`make ci`) — **142 tests passing** after migration

---

## 8. Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial decision, migration, and documentation sync |
