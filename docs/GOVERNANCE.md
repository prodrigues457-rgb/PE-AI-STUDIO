# PE AI Studio — Engineering Governance

**Version:** 1.0  
**Date:** 2026-07-22

---

## Process: RFC → Discussão → ADR → Implementação

All architectural and structural changes follow this sequence:

```mermaid
flowchart TD
    rfc[RFC Proposed]
    discuss[Discussao]
    adr[ADR Accepted]
    impl[Implementacao]
    rfc --> discuss
    discuss --> adr
    adr --> impl
```

| Phase | Artefact | Rule |
|-------|----------|------|
| **RFC** | `rfc/NNNN-*.md` | Proposes change; no code |
| **Discussão** | Review comments, plan iteration | Resolves open questions |
| **ADR** | `adr/NNNN-*.md` | Accepted before implementation |
| **Implementação** | Code, tests, docs | Only after ADR acceptance |

See [`adr/README.md`](../adr/README.md) for ADR rules.

---

## Architecture authority

| Document | Role |
|----------|------|
| [Constitution](00_Constitution.md) | Inviolable principles |
| [Software Architecture Bible](Software_Architecture_Bible.md) | Architecture v1.0 specification |
| [ADRs](../adr/README.md) | Evolving decisions |
| [C4 Model](c4/README.md) | Structural views |

No architectural change without an ADR. Bible v1.0 boundary changes require CTO approval.

---

## Shared kernel rules

Approved top-level packages under `src/shared/`:

```
shared/
├── domain/           # Primitives, events, errors, types
├── application/      # Shared application abstractions
├── infrastructure/   # Shared infra implementations
└── contracts/        # Port/protocol interfaces by concern
```

### Forbidden packages

The following must **never** be created:

- `shared/utils/`
- `shared/common/`
- `shared/helpers/`
- `shared/misc/`
- Any generic catch-all at repository root (`common/`, `helpers/`, etc.)

**Rationale:** [ADR-0024](../adr/0024-remove-shared-utils.md)

### Code placement

Every reusable module must belong to an explicit layer or bounded context. When in doubt, use the relocation table in ADR-0024.

---

## Quality gates

Before merge:

```bash
make ci
make architecture   # when available in Sprint 0 correction
```

---

## Sprint gates

| Gate | Document |
|------|----------|
| Sprint 0 complete | [SPRINT_0_VALIDATION.md](SPRINT_0_VALIDATION.md) |
| Sprint 1 ready | [IMPLEMENTATION_READINESS_REPORT.md](IMPLEMENTATION_READINESS_REPORT.md) |

---

## Document history

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial governance; ADR-0024 shared/utils removal |
