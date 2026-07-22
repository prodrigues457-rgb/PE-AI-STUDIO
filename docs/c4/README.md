# C4 Model — PE AI Studio

**Version:** 1.0  
**Status:** Official Architecture Documentation  
**Baseline:** Architecture v1.0 (Frozen)  
**References:** [Software Architecture Bible](../Software_Architecture_Bible.md), [ADRs](../../adr/README.md), [PRDs](../04_PRD/README.md)

---

## About the C4 Model

The [C4 Model](https://c4model.com/) describes software architecture at four zoom levels:

| Level | Name | Audience | PE AI Studio Document |
|-------|------|----------|----------------------|
| 1 | System Context | Everyone | [01-system-context.md](01-system-context.md) |
| 2 | Containers | Architects, DevOps | [02-containers.md](02-containers.md) |
| 3 | Components | Developers | [03-components.md](03-components.md) |
| 4 | Code | Developers | [04-code-organization.md](04-code-organization.md) |

Each level adds detail without changing the story. Relationships are explained at every level.

---

## Notation

Diagrams use Mermaid flowchart syntax with C4-inspired labeling:

- **Person** — human actor outside the system
- **System** — software system boundary
- **Container** — deployable/runnable unit
- **Component** — logical module within a container
- **External System** — third-party software

Relationship labels describe **what** flows across the boundary and **why**.

---

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial C4 model derived from Architecture Bible v1.0 |
