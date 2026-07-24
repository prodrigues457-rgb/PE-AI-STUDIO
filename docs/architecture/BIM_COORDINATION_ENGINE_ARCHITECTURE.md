# BIM Coordination Engine Architecture

## AUT-12 — Autoridade Máxima sobre Compatibilização BIM

| Field                    | Value                                                                                         |
| ------------------------ | --------------------------------------------------------------------------------------------- |
| **Document ID**          | AUT12-PEAI-2026                                                                               |
| **Version**              | 1.0                                                                                           |
| **Status**               | **Active — Maximum BIM Coordination Authority**                                               |
| **Owner**                | Chief Systems Architect · BIM Lead                                                            |
| **Issued under**         | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #174                    |
| **Parent authority**     | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01               |
| **Revit alignment**      | [Revit Execution Engine Architecture](REVIT_EXECUTION_ENGINE_ARCHITECTURE.md) AUT06           |
| **Validation alignment** | [Validation Execution Engine Architecture](VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md) AUT13 |
| **Last Reviewed**        | 2026-07-23                                                                                    |
| **Nature**               | **BIM coordination** — clash · federation · BCF — **never architectural decisions**           |

**Autoridade:** Executa compatibilização BIM — clash detection · issue tracking · coordination views · model federation · BCF · IFC validation · version comparison.

---

## 1. Coordination Operations (`AUT_BIM_*`)

| Domain     | Coverage                            |
| ---------- | ----------------------------------- |
| Detection  | Clash Detection                     |
| Tracking   | Issue Tracking · BCF                |
| Views      | Coordination Views                  |
| Federation | Model Federation                    |
| Validation | IFC Validation · Version Comparison |

**AUT12R1:** Clash **classification** rules from DEC/INT — AUT12 detects only.

**AUT12R2:** BCF **export** mandatory on issue batch close.

---

## 2. Mermaid

```mermaid
flowchart TB
    AUT06[AUT06 Revit] --> FED[Model Federation]
    AUT04[AUT04 Rhino] --> FED
    FED --> AUT12[AUT-12 BIM Coordination]
    AUT12 --> CLASH[Clash Detection]
    CLASH --> BCF[BCF / Issues]
    BCF --> AUT13[AUT-13 Validation]
```

---

## 3. Rules — AUT12R1–AUT12R50

| Rule             | Statement                                                                         |
| ---------------- | --------------------------------------------------------------------------------- |
| **AUT12R1**      | Clash rules **DEC/INT** — detect only.                                            |
| **AUT12R2**      | BCF **export** on batch close.                                                    |
| **AUT12R3**      | No design resolution decisions.                                                   |
| **AUT12R4**      | Federation **CRS** aligned.                                                       |
| **AUT12R5**      | IFC **validate** pre-clash.                                                       |
| **AUT12R6**      | Version compare **MEM06** ref.                                                    |
| **AUT12R7**      | Issue **severity** enum fixed.                                                    |
| **AUT12R8**      | Coordination view **naming** standard.                                            |
| **AUT12R9**      | False positive **triage** Human L3.                                               |
| **AUT12R10**     | Clash **tolerance** declare in spec.                                              |
| **AUT12R11–R50** | Compatible AUT06 · AUT13 · MEM06 · INT05 · audit · no DEV30R12 · retention · etc. |

---

## Integration Index

| Document                                                                                | Integration |
| --------------------------------------------------------------------------------------- | ----------- |
| [Revit Execution Engine Architecture](REVIT_EXECUTION_ENGINE_ARCHITECTURE.md)           | AUT06       |
| [Validation Execution Engine Architecture](VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md) | AUT13       |
| [Version Graph Engine Architecture](VERSION_GRAPH_ENGINE_ARCHITECTURE.md)               | MEM06       |
| [Governance](../GOVERNANCE.md)                                                          | #120        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT12-PEAI-2026 |
