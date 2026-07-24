# Document Generation Engine Architecture

## AUT-11 — Autoridade Máxima sobre Geração Documental

| Field                       | Value                                                                                   |
| --------------------------- | --------------------------------------------------------------------------------------- |
| **Document ID**             | AUT11-PEAI-2026                                                                         |
| **Version**                 | 1.0                                                                                     |
| **Status**                  | **Active — Maximum Document Generation Authority**                                      |
| **Owner**                   | Chief Systems Architect · Documentation Lead                                            |
| **Issued under**            | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #173              |
| **Parent authority**        | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01         |
| **Comprehension alignment** | [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md) DOC01       |
| **Last Reviewed**           | 2026-07-23                                                                              |
| **Nature**                  | **Document generation** — PDF · DWG · IFC · reports — **never architectural decisions** |

**Autoridade:** Gera documentação automaticamente — PDF · DWG · IFC · DOCX · XLSX · schedules · reports · legends · specifications · issue logs · revision control.

---

## 1. Document Outputs (`AUT_DOCGEN_*`)

| Format   | Coverage                                           |
| -------- | -------------------------------------------------- |
| Drawings | PDF · DWG                                          |
| BIM      | IFC                                                |
| Office   | DOCX · XLSX                                        |
| Project  | Schedules · Reports · Legends · Specs · Issue Logs |
| Control  | Revision Control                                   |

**AUT11R1:** Revision **must** sync MEM04 design history.

**AUT11R2:** Spec text **INT05** source — AUT11 assembles only.

---

## 2. Mermaid

```mermaid
flowchart LR
    AUT04[AUT04] --> DWG
    AUT06[AUT06] --> IFC
    AUT08[AUT08] --> DWG
    subgraph AUT11["AUT-11 Document Generation"]
        ASM[Assemble]
        REV[Revision Control]
        OUT[PDF · DOCX · XLSX]
    end
    DWG --> ASM
    IFC --> ASM
    ASM --> REV --> OUT
    OUT --> MEM[MEM01 L07]
```

---

## 3. Rules — AUT11R1–AUT11R50

| Rule             | Statement                                                                                              |
| ---------------- | ------------------------------------------------------------------------------------------------------ |
| **AUT11R1**      | Revision **MEM04** sync.                                                                               |
| **AUT11R2**      | Spec **INT05** assemble only.                                                                          |
| **AUT11R3**      | No design content invention.                                                                           |
| **AUT11R4**      | Title block **project template**.                                                                      |
| **AUT11R5**      | Issue log **append-only**.                                                                             |
| **AUT11R6**      | PDF **PDF/A** option declare.                                                                          |
| **AUT11R7**      | IFC **schema** version pin.                                                                            |
| **AUT11R8**      | Schedule **field** whitelist.                                                                          |
| **AUT11R9**      | Legend **symbol** registry.                                                                            |
| **AUT11R10**     | Export **naming** convention.                                                                          |
| **AUT11R11–R50** | Compatible DOC01 · MEM04 · AUT08 · AUT06 · audit · no DEV30R12 · retention · client brand MEM03 · etc. |

---

## Integration Index

| Document                                                                          | Integration |
| --------------------------------------------------------------------------------- | ----------- |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)       | DOC01       |
| [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)       | MEM04       |
| [AutoCAD Execution Engine Architecture](AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md) | AUT08       |
| [Governance](../GOVERNANCE.md)                                                    | #119        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT11-PEAI-2026 |
