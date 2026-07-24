# Release Roadmap

## PGM-05 — Roadmap de Release

| Field             | Value                                                                         |
| ----------------- | ----------------------------------------------------------------------------- |
| **Document ID**   | PGM05-PEAI-2026                                                               |
| **Version**       | 1.0                                                                           |
| **Status**        | **Normative — Release Roadmap Authority**                                     |
| **Owner**         | CTO · Release Manager                                                         |
| **Parent**        | [PGM01](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md)                              |
| **Gate process**  | [RFC-0004 Release Readiness](../governance/rfc/RFC-0004-release-readiness.md) |
| **Last Reviewed** | 2026-07-23                                                                    |

---

## Milestones

| Milestone   | Version    | Objective                   | Required Sprints              | Acceptance                                       | Target Date | Status      |
| ----------- | ---------- | --------------------------- | ----------------------------- | ------------------------------------------------ | ----------- | ----------- |
| **Alpha**   | v0.1.0     | Runtime + memory + decision | SPR01 · SPR02 · SPR03         | Compilable · memory persists · deterministic DEC | TBD         | Not Started |
| **Beta**    | v0.5.0     | Rhino + GH + workflow       | SPR04 · SPR05 · SPR06 · SPR07 | Geometry in Rhino · GH defs · auto workflow      | TBD         | Not Started |
| **RC1**     | v0.9.0     | Desktop shell               | SPR08                         | Visual platform operation                        | TBD         | Not Started |
| **RC2**     | v0.95.0    | Architect agent             | SPR09                         | End-to-end architectural task                    | TBD         | Not Started |
| **MVP 1.0** | **v1.0.0** | Full product                | SPR10                         | [SPR10 acceptance](../sprints/SPRINT_10_MVP.md)  | TBD         | Not Started |

### Legacy releases (MEP Python track)

| Milestone             | Version | Status                                           |
| --------------------- | ------- | ------------------------------------------------ |
| Architecture Release  | AR01    | **Completed**                                    |
| Implementation v1.1.0 | v1.1.0  | **Completed** (Project Brain)                    |
| MEP v2.0 Production   | v2.0.0  | Planned — [MASTER_PROGRAM](../MASTER_PROGRAM.md) |

---

## Mermaid

```mermaid
flowchart LR
    A[Alpha v0.1] --> B[Beta v0.5]
    B --> RC1[RC1 v0.9]
    RC1 --> RC2[RC2 v0.95]
    RC2 --> MVP[MVP 1.0]
    SPR01 --> A
    SPR04 --> B
    SPR08 --> RC1
    SPR09 --> RC2
    SPR10 --> MVP
```

---

## Rules — PGM05R1–PGM05R10

| Rule            | Statement                                                                        |
| --------------- | -------------------------------------------------------------------------------- |
| **PGM05R1**     | Release **requires** RFC-0004 pass.                                              |
| **PGM05R2**     | MVP 1.0 **requires** SPR10 complete.                                             |
| **PGM05R3–R10** | Semver ENG08 · dates indicative · blocked debt TD critical · POST-IT gate · etc. |

---

## Integration Index

| Document                                                                               | Integration |
| -------------------------------------------------------------------------------------- | ----------- |
| [Release Engineering Architecture](../engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) | ENG08       |
| [Governance](../GOVERNANCE.md)                                                         | #147        |

---

## Document History

| Version | Date       | Author          | Changes                   |
| ------- | ---------- | --------------- | ------------------------- |
| 1.0     | 2026-07-23 | Release Manager | Initial — PGM05-PEAI-2026 |
