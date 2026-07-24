# ADR-0002: Rhino First Strategy

| Field                   | Value                                                                                                                                                                                             |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | ADR0002-PEAI-2026                                                                                                                                                                                 |
| **Status**              | **Accepted**                                                                                                                                                                                      |
| **Date**                | 2026-07-23                                                                                                                                                                                        |
| **Parent**              | [ADR-0001 Architecture Freeze v1.0](ADR-0001-architecture-freeze-v1.md)                                                                                                                           |
| **Execution alignment** | [AUT04 Rhino Execution Engine](../../architecture/RHINO_EXECUTION_ENGINE_ARCHITECTURE.md) · [AUT05 Grasshopper Execution Engine](../../architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md) |

---

## Objective

Define **Rhino as the primary execution environment** of PE AI Studio.

Grasshopper is a **first-class computational design environment**.

All geometry execution **must prioritize Rhino integration**.

---

## Alternatives Evaluated

| Alternative        | Evaluation                                                                 |
| ------------------ | -------------------------------------------------------------------------- |
| **Revit First**    | Rejected for primary geometry — BIM coordination secondary (AUT06 · AUT12) |
| **Standalone CAD** | Rejected — loses professional workflow integration                         |
| **Browser CAD**    | Rejected — insufficient for computational design depth                     |
| **Rhino First**    | **Accepted**                                                               |

---

## Decision

**Rhino First** — with Grasshopper as co-primary for parametric design.

| Priority | Platform                 | AUT ref       |
| -------- | ------------------------ | ------------- |
| 1        | Rhino                    | AUT04 · AUT02 |
| 1        | Grasshopper              | AUT05 · AUT03 |
| 2        | Revit                    | AUT06         |
| 3        | QGIS · AutoCAD · 3ds Max | AUT07–AUT09   |

---

## Consequences

- SPR04 · SPR05 are **critical path** to MVP
- Plugin investment prioritizes `plugins/rhino` · `plugins/grasshopper`
- Revit/BIM workflows integrate **after** Rhino/GH geometry path proven

---

## Status

**Accepted**
