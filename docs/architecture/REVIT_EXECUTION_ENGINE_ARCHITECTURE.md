# Revit Execution Engine Architecture

## AUT-06 — Autoridade Máxima sobre Execução BIM Revit

| Field                | Value                                                                                      |
| -------------------- | ------------------------------------------------------------------------------------------ |
| **Document ID**      | AUT06-PEAI-2026                                                                            |
| **Version**          | 1.0                                                                                        |
| **Status**           | **Active — Maximum Revit Execution Authority**                                             |
| **Owner**            | Chief Systems Architect · BIM Lead                                                         |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #168                 |
| **Parent authority** | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01            |
| **BIM alignment**    | [BIM Coordination Engine Architecture](BIM_COORDINATION_ENGINE_ARCHITECTURE.md) AUT12      |
| **Interop**          | Rhino.Inside.Revit · IFC                                                                   |
| **Last Reviewed**    | 2026-07-23                                                                                 |
| **Nature**           | **Revit execution** — families · levels · transactions — **never architectural decisions** |

**Autoridade:** Executa operações BIM aprovadas — Revit API · families · levels · views · sheets · schedules · parameters · worksets · transactions · model sync · IFC · Rhino.Inside.Revit.

---

## 1. Revit Operations (`AUT_RVT_*`)

| Domain        | Coverage                       |
| ------------- | ------------------------------ |
| Model         | Families · Levels · Parameters |
| Documentation | Views · Sheets · Schedules     |
| Collaboration | Worksets · Sync                |
| Interop       | IFC export/import · RiR        |
| Transaction   | Revit Transaction Model        |

**AUT06R1:** AUT06 **forbidden** from design intent — DEC02 · AIL only.

**AUT06R2:** Every mutation **within** Revit TransactionGroup when batch.

---

## 2. Mermaid

```mermaid
flowchart TB
    DEC[DEC02] --> KRN[KRN04]
    KRN --> AUT06[AUT-06 Revit Execution]
    AUT06 --> TXN[Transactions]
    TXN --> API[Revit API]
    API --> IFC[IFC / Sync]
    AUT06 --> AUT12[AUT-12 BIM Coordination]
    RiR[Rhino.Inside.Revit] --> AUT06
```

---

## 3. Rules — AUT06R1–AUT06R50

| Rule             | Statement                                                                                                                                                                                                  |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **AUT06R1**      | No architectural decisions.                                                                                                                                                                                |
| **AUT06R2**      | TransactionGroup **batch** policy.                                                                                                                                                                         |
| **AUT06R3**      | Workset **checkout** before write.                                                                                                                                                                         |
| **AUT06R4**      | Family **type catalog** registry.                                                                                                                                                                          |
| **AUT06R5**      | Parameter **binding** schema validate.                                                                                                                                                                     |
| **AUT06R6**      | IFC **schema** declare export.                                                                                                                                                                             |
| **AUT06R7**      | Sync **central** lock policy.                                                                                                                                                                              |
| **AUT06R8**      | View template **read-only** unless spec.                                                                                                                                                                   |
| **AUT06R9**      | Sheet **numbering** project rule.                                                                                                                                                                          |
| **AUT06R10**     | Schedule **field** whitelist.                                                                                                                                                                              |
| **AUT06R11–R50** | Compatible AUT12 · AUT13 · MEM01 · KRN · DEC · RiR handoff AUT04/05 · audit permanent · rollback TransactionGroup · Human L4 delete · no DEV30R12 · CI schema · deterministic · retention permanent · etc. |

---

## Integration Index

| Document                                                                                | Integration |
| --------------------------------------------------------------------------------------- | ----------- |
| [BIM Coordination Engine Architecture](BIM_COORDINATION_ENGINE_ARCHITECTURE.md)         | AUT12       |
| [Validation Execution Engine Architecture](VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md) | AUT13       |
| [Governance](../GOVERNANCE.md)                                                          | #114        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT06-PEAI-2026 |
