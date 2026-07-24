# Quality Dashboard

## PGM-08 — Dashboard de Qualidade

| Field            | Value                                                                                                                                                           |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**  | PGM08-PEAI-2026                                                                                                                                                 |
| **Version**      | 1.0                                                                                                                                                             |
| **Status**       | **Normative — Quality Metrics Authority**                                                                                                                       |
| **Owner**        | Test Architect · Quality Lead                                                                                                                                   |
| **Parent**       | [PGM01](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md)                                                                                                                |
| **Authority**    | [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG07 · [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06 |
| **Last Updated** | 2026-07-23                                                                                                                                                      |

---

## Metrics

| Metric                | Target                  | Current              | Gate             | Status |
| --------------------- | ----------------------- | -------------------- | ---------------- | ------ |
| **Unit Tests**        | Pass 100%               | 172/173 pass         | PR blocking      | ✓      |
| **Integration Tests** | Pass 100%               | API integration pass | PR blocking      | ✓      |
| **Performance**       | ENG11 budgets           | Not measured         | Pre-release      | ○      |
| **Memory**            | No leak smoke           | Not measured         | SPR02            | ○      |
| **Security**          | ENG09 scan              | pip-audit warn       | PR advisory      | ◐      |
| **Code Coverage**     | fail_under 0 (advisory) | Advisory             | Sprint 14 target | ◐      |
| **Static Analysis**   | Ruff + mypy clean       | Ruff clean           | PR blocking      | ✓      |
| **CI**                | `make ci` green         | Green                | Merge gate       | ✓      |
| **Regression**        | 0 regressions           | 0 known              | Release          | ✓      |

---

## By Track (SPR readiness)

| Track       | Test harness  | Status      |
| ----------- | ------------- | ----------- |
| Bootstrap   | Planned SPR01 | Not Started |
| Memory      | Planned SPR02 | Not Started |
| Rhino       | Planned SPR04 | Not Started |
| Grasshopper | Planned SPR05 | Not Started |
| E2E MVP     | Planned SPR10 | Not Started |

---

## Mermaid

```mermaid
flowchart LR
    CI[CI Green] --> QD[PGM-08 Quality]
    UT[Unit Tests] --> QD
    IT[Integration] --> QD
    SA[Static Analysis] --> QD
    QD --> PGM07[PGM-07 Executive]
```

---

## Rules — PGM08R1–PGM08R10

| Rule            | Statement                                                     |
| --------------- | ------------------------------------------------------------- |
| **PGM08R1**     | CI red **blocks** all releases.                               |
| **PGM08R2**     | SPR platform tests **before** GA per ENG02R14.                |
| **PGM08R3–R10** | ENG06 gates · coverage promotion · perf baseline SPR10 · etc. |

---

## Integration Index

| Document                                           | Integration   |
| -------------------------------------------------- | ------------- |
| [Testing Strategy](../testing/TESTING_STRATEGY.md) | Test taxonomy |
| [Governance](../GOVERNANCE.md)                     | #150          |

---

## Document History

| Version | Date       | Author         | Changes                   |
| ------- | ---------- | -------------- | ------------------------- |
| 1.0     | 2026-07-23 | Test Architect | Initial — PGM08-PEAI-2026 |
