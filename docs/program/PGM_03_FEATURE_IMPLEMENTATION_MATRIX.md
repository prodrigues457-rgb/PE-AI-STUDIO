# Feature Implementation Matrix

## PGM-03 — Matriz de Implementação de Features

| Field             | Value                                            |
| ----------------- | ------------------------------------------------ |
| **Document ID**   | PGM03-PEAI-2026                                  |
| **Version**       | 1.0                                              |
| **Status**        | **Normative — Feature Tracking Authority**       |
| **Owner**         | Chief Product Architect                          |
| **Parent**        | [PGM01](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md) |
| **Last Reviewed** | 2026-07-23                                       |

Every feature **SHALL** map to: Architecture · Engineering · Sprint · Packages · Tests · Acceptance · Release · Status.

---

## Matrix

| Feature           | Architecture        | Engineering | Sprint | Packages                 | Tests            | Acceptance       | Release     | Status        |
| ----------------- | ------------------- | ----------- | ------ | ------------------------ | ---------------- | ---------------- | ----------- | ------------- |
| Runtime bootstrap | KRN01 · IMP02       | ENG02       | SPR01  | core · kernel            | Unit · bootstrap | Runtime starts   | Alpha       | Not Started   |
| Project memory    | MEM01 · IMP03       | ENG02       | SPR02  | memory                   | Integration      | Survives restart | Alpha       | Not Started   |
| Semantic search   | MEM05               | ENG07       | SPR02  | memory · vector          | Contract         | Ranked results   | Alpha       | Not Started   |
| Decision engine   | DEC02               | ENG02       | SPR03  | decision                 | Unit             | Deterministic    | Alpha       | Not Started   |
| Rhino geometry    | AUT04 · ADR-0002    | ENG02       | SPR04  | execution · rhino plugin | Rhino harness    | Creates geometry | Beta        | Not Started   |
| GH definitions    | AUT05               | ENG02       | SPR05  | grasshopper plugin       | GH harness       | AI generates .gh | Beta        | Not Started   |
| Design history    | MEM04               | ENG02       | SPR06  | history                  | Integration      | Rollback works   | Beta        | Not Started   |
| Workflow auto     | KRN03 · AUT01       | ENG02       | SPR07  | workflow                 | E2E              | Full pipeline    | Beta        | Not Started   |
| Desktop UI        | DEV29 · HIX         | ENG12       | SPR08  | apps/desktop             | E2E              | Visual operation | RC1         | Not Started   |
| Architect agent   | AUT01–03            | ENG02       | SPR09  | agents                   | E2E              | End-to-end task  | RC2         | Not Started   |
| MVP integration   | AR01 · SPR10        | ENG08       | SPR10  | All                      | Full suite       | MVP criteria     | **MVP 1.0** | Not Started   |
| Project Brain API | API_ARCH · ADR-0025 | MEP         | MEP S2 | project_brain            | 173 tests        | REST CRUD        | v1.1.0      | **Completed** |

---

## Rules — PGM03R1–PGM03R10

| Rule            | Statement                                                                          |
| --------------- | ---------------------------------------------------------------------------------- |
| **PGM03R1**     | No feature without architecture doc ref.                                           |
| **PGM03R2**     | No feature without sprint assignment.                                              |
| **PGM03R3–R10** | Acceptance from sprint doc · release from PGM05 · status enum · weekly sync · etc. |

---

## Integration Index

| Document                                             | Integration |
| ---------------------------------------------------- | ----------- |
| [Execution Sprints](../sprints/EXECUTION_SPRINTS.md) | SPR01–10    |
| [Governance](../GOVERNANCE.md)                       | #145        |

---

## Document History

| Version | Date       | Author            | Changes                   |
| ------- | ---------- | ----------------- | ------------------------- |
| 1.0     | 2026-07-23 | Product Architect | Initial — PGM03-PEAI-2026 |
