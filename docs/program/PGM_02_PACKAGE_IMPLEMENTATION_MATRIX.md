# Package Implementation Matrix

## PGM-02 — Matriz de Implementação de Packages

| Field             | Value                                                                          |
| ----------------- | ------------------------------------------------------------------------------ |
| **Document ID**   | PGM02-PEAI-2026                                                                |
| **Version**       | 1.0                                                                            |
| **Status**        | **Normative — Package Tracking Authority**                                     |
| **Owner**         | Platform Engineering Lead                                                      |
| **Parent**        | [PGM01 Master Implementation Roadmap](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md) |
| **Blueprint**     | [Engineering Blueprint](../engineering/ENGINEERING_BLUEPRINT.md) ENG02 §5      |
| **Last Reviewed** | 2026-07-23                                                                     |

**Autoridade:** Regista **cada package** — owner · sprint · deps · status · coverage · tests · docs · release · acceptance.

---

## Matrix

| Package                    | Owner       | Sprint     | Dependencies         | Status        | Coverage | Tests | Documentation | Release | Acceptance   |
| -------------------------- | ----------- | ---------- | -------------------- | ------------- | -------- | ----- | ------------- | ------- | ------------ |
| `packages/core`            | Platform    | SPR01      | —                    | Not Started   | —        | —     | ENG02         | —       | SPR01        |
| `packages/kernel`          | Runtime     | SPR01      | core                 | Not Started   | —        | —     | KRN01         | —       | SPR01        |
| `packages/shared`          | Platform    | SPR01      | core                 | Not Started   | —        | —     | ENG02         | —       | SPR01        |
| `packages/contracts`       | Architect   | SPR01      | —                    | Not Started   | —        | —     | ENG02         | —       | SPR01        |
| `packages/memory`          | Memory Lead | SPR02      | kernel · shared      | Not Started   | —        | —     | MEM01 · IMP03 | —       | SPR02        |
| `packages/vector`          | AI Arch     | SPR02      | memory               | Not Started   | —        | —     | MEM07         | —       | SPR02        |
| `packages/context`         | Runtime     | SPR02      | memory · kernel      | Not Started   | —        | —     | KRN08         | —       | SPR02        |
| `packages/history`         | Memory Lead | SPR02      | memory               | Not Started   | —        | —     | MEM04         | —       | SPR02        |
| `packages/decision`        | AI Arch     | SPR03      | memory · reasoning   | Not Started   | —        | —     | DEC02         | —       | SPR03        |
| `packages/reasoning`       | AI Arch     | SPR03      | core                 | Not Started   | —        | —     | RA            | —       | SPR03        |
| `packages/execution`       | Systems     | SPR04      | kernel · decision    | Not Started   | —        | —     | AUT01         | —       | SPR04        |
| `packages/geometry`        | Rhino Lead  | SPR04      | execution            | Not Started   | —        | —     | AUT04         | —       | SPR04        |
| `packages/workflow`        | Systems     | SPR07      | kernel · execution   | Not Started   | —        | —     | KRN03         | —       | SPR07        |
| `packages/agents`          | AI Arch     | SPR09      | execution · decision | Not Started   | —        | —     | AUT02/03      | —       | SPR09        |
| `packages/plugins`         | Platform    | SPR01 stub | kernel               | Not Started   | —        | —     | KRN10         | —       | SPR07        |
| `plugins/rhino`            | Rhino Lead  | SPR04      | execution · geometry | Not Started   | —        | —     | AUT04         | —       | SPR04        |
| `plugins/grasshopper`      | Parametric  | SPR05      | execution · rhino    | Not Started   | —        | —     | AUT05         | —       | SPR05        |
| `plugins/revit`            | BIM Lead    | SPR06+     | execution            | Not Started   | —        | —     | AUT06         | —       | Post-MVP     |
| `packages/sdk`             | Architect   | SPR08      | core packages        | Not Started   | —        | —     | DEV02         | —       | SPR08        |
| `packages/api`             | Platform    | SPR08      | sdk                  | Not Started   | —        | —     | DEV02         | —       | SPR08        |
| `apps/desktop`             | Product     | SPR08      | api · sdk            | Not Started   | —        | —     | SPR08         | —       | SPR08        |
| `src/atlas/project_brain/` | Backend     | MEP S2     | —                    | **Completed** | Advisory | 173   | Sprint 2      | v1.1.0  | Sprint 2 val |

---

## Rules — PGM02R1–PGM02R10

| Rule            | Statement                                                                                                      |
| --------------- | -------------------------------------------------------------------------------------------------------------- |
| **PGM02R1**     | Every ENG02 package **must** appear in matrix.                                                                 |
| **PGM02R2**     | Status change **requires** sprint ref.                                                                         |
| **PGM02R3**     | Completed **requires** acceptance sprint pass.                                                                 |
| **PGM02R4–R10** | Owner mandatory · deps acyclic · coverage target ENG06 · docs manifest · release semver · weekly update · etc. |

---

## Integration Index

| Document                                                       | Integration |
| -------------------------------------------------------------- | ----------- |
| [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) | ENG03       |
| [Governance](../GOVERNANCE.md)                                 | #144        |

---

## Document History

| Version | Date       | Author        | Changes                   |
| ------- | ---------- | ------------- | ------------------------- |
| 1.0     | 2026-07-23 | Platform Lead | Initial — PGM02-PEAI-2026 |
