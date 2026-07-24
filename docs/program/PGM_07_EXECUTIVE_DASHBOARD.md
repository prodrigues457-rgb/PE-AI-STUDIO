# Executive Dashboard

## PGM-07 — Dashboard Executivo

| Field            | Value                                            |
| ---------------- | ------------------------------------------------ |
| **Document ID**  | PGM07-PEAI-2026                                  |
| **Version**      | 1.0                                              |
| **Status**       | **Normative — Executive KPI Authority**          |
| **Owner**        | CTO · TPM                                        |
| **Parent**       | [PGM01](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md) |
| **Last Updated** | 2026-07-23                                       |

Rollup KPIs — updated at **weekly program review**.

---

## KPIs

| KPI                           | Target        | Current       | Status | Source                      |
| ----------------------------- | ------------- | ------------- | ------ | --------------------------- |
| **Architecture Completion**   | 100%          | **100%**      | ✓      | CA docs + ADR-0001 freeze   |
| **Engineering Completion**    | 100%          | **~45%**      | ◐      | ENG01–12 spec · packages 0% |
| **Sprint Completion (SPR)**   | 100%          | **0%**        | ○      | SPR01–10 not started        |
| **Package Completion**        | 100%          | **~5%**       | ○      | PGM02 — project_brain only  |
| **Test Coverage**             | ≥80% domain   | Advisory      | ◐      | 173 Python tests            |
| **Documentation Coverage**    | Manifest 100% | **~95%**      | ◐      | GOVERNANCE #1–142           |
| **Open RFCs**                 | 0 blocking    | **0**         | ✓      | RFC template only           |
| **Open Risks (H/H)**          | 0             | **0**         | ✓      | PGM06                       |
| **Technical Debt (Critical)** | 0             | **1**         | ⚠      | TD-003 packages/            |
| **Release Readiness**         | MVP           | **Not Ready** | ○      | PGM05 pre-Alpha             |

---

## Mermaid

```mermaid
flowchart TB
    subgraph KPIs["Executive KPIs"]
        A[Architecture 100%]
        E[Engineering 45%]
        S[Sprints 0%]
        P[Packages 5%]
        R[Release Not Ready]
    end
    PGM07[PGM-07 Dashboard] --> KPIs
    PGM01[PGM-01 Roadmap] --> PGM07
    PGM04[PGM-04 Debt] --> PGM07
    PGM06[PGM-06 Risks] --> PGM07
```

---

## Rules — PGM07R1–PGM07R10

| Rule            | Statement                                                |
| --------------- | -------------------------------------------------------- |
| **PGM07R1**     | KPI update **weekly** minimum.                           |
| **PGM07R2**     | Critical debt **blocks** release readiness KPI green.    |
| **PGM07R3–R10** | Source doc citation · CTO review · trend tracking · etc. |

---

## Integration Index

| Document                                         | Integration |
| ------------------------------------------------ | ----------- |
| [Quality Dashboard](PGM_08_QUALITY_DASHBOARD.md) | PGM08       |
| [Governance](../GOVERNANCE.md)                   | #149        |

---

## Document History

| Version | Date       | Author | Changes                   |
| ------- | ---------- | ------ | ------------------------- |
| 1.0     | 2026-07-23 | TPM    | Initial — PGM07-PEAI-2026 |
