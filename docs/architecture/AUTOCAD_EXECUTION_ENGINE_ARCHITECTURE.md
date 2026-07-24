# AutoCAD Execution Engine Architecture

## AUT-08 — Autoridade Máxima sobre Execução CAD

| Field                  | Value                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------- |
| **Document ID**        | AUT08-PEAI-2026                                                                             |
| **Version**            | 1.0                                                                                         |
| **Status**             | **Active — Maximum AutoCAD Execution Authority**                                            |
| **Owner**              | Chief Systems Architect · CAD Lead                                                          |
| **Issued under**       | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #170                  |
| **Parent authority**   | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01             |
| **Document alignment** | [Document Generation Engine Architecture](DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md) AUT11 |
| **Last Reviewed**      | 2026-07-23                                                                                  |
| **Nature**             | **AutoCAD execution** — DWG · layouts · annotations — **never architectural decisions**     |

**Autoridade:** Executa operações CAD — DWG · layers · blocks · xrefs · layouts · viewports · dimensions · hatches · annotations · transactions · scripts.

---

## 1. CAD Operations (`AUT_ACAD_*`)

| Domain        | Coverage                                                 |
| ------------- | -------------------------------------------------------- |
| Drawing       | DWG · Layers · Blocks · Xrefs                            |
| Documentation | Layouts · Viewports · Dimensions · Hatches · Annotations |
| Execution     | Transactions · Scripts                                   |

**AUT08R1:** Xref **path** project-relative only.

**AUT08R2:** Layout **scale** from DEC-approved sheet spec.

---

## 2. Mermaid

```mermaid
flowchart TB
    DEC[DEC02] --> KRN[KRN04]
    KRN --> AUT08[AUT-08 AutoCAD Execution]
    AUT08 --> DWG[DWG Model Space]
    AUT08 --> LAY[Layouts / Viewports]
    LAY --> AUT11[AUT-11 Document Gen]
```

---

## 3. Rules — AUT08R1–AUT08R50

| Rule             | Statement                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------ |
| **AUT08R1**      | Xref **project-relative**.                                                                 |
| **AUT08R2**      | Layout scale **DEC spec**.                                                                 |
| **AUT08R3**      | No design decisions.                                                                       |
| **AUT08R4**      | Block **name** registry.                                                                   |
| **AUT08R5**      | Layer **standard** AIA/ISO declare.                                                        |
| **AUT08R6**      | Dimension **style** project table.                                                         |
| **AUT08R7**      | Hatch **pattern** whitelist.                                                               |
| **AUT08R8**      | Script **signed** registry.                                                                |
| **AUT08R9**      | Transaction **atomic** batch.                                                              |
| **AUT08R10**     | Export **AUT11** handoff DWG/PDF.                                                          |
| **AUT08R11–R50** | Compatible AUT11 · MEM01 · KRN · audit · no DEV30R12 · retention · xref bind policy · etc. |

---

## Integration Index

| Document                                                                              | Integration |
| ------------------------------------------------------------------------------------- | ----------- |
| [Document Generation Engine Architecture](DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md) | AUT11       |
| [Governance](../GOVERNANCE.md)                                                        | #116        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT08-PEAI-2026 |
