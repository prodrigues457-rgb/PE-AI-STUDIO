# Render Pipeline Engine Architecture

## AUT-10 — Autoridade Máxima sobre Pipeline de Render

| Field                  | Value                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------- |
| **Document ID**        | AUT10-PEAI-2026                                                                             |
| **Version**            | 1.0                                                                                         |
| **Status**             | **Active — Maximum Render Pipeline Authority**                                              |
| **Owner**              | Chief Systems Architect · Visualization Lead                                                |
| **Issued under**       | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #172                  |
| **Parent authority**   | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01             |
| **Platform alignment** | [3ds Max Execution Engine Architecture](THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md) AUT09 |
| **Last Reviewed**      | 2026-07-23                                                                                  |
| **Nature**             | **Render automation** — queue · batch · export — **never architectural decisions**          |

**Autoridade:** Automatiza geração de imagens — render queue · camera sets · lighting presets · batch rendering · HDRI · material overrides · AI post-processing · quality profiles · naming · export.

---

## 1. Render Pipeline (`AUT_RND_*`)

| Stage   | Coverage                                |
| ------- | --------------------------------------- |
| Queue   | Render Queue · Priority                 |
| Setup   | Camera Sets · Lighting Presets · HDRI   |
| Execute | Batch Rendering · Quality Profiles      |
| Post    | AI Post Processing · Material Overrides |
| Output  | Naming · Export                         |

**AUT10R1:** Render job **must** cite DEC-approved view list or sheet spec.

**AUT10R2:** AI post **never** alters geometry — image pipeline only.

---

## 2. Mermaid

```mermaid
flowchart TB
    DEC[DEC02 Views] --> AUT10[AUT-10 Render Pipeline]
    AUT09[AUT-09 3ds Max] --> AUT10
    AUT10 --> Q[Render Queue]
    Q --> BATCH[Batch Render]
    BATCH --> POST[AI Post]
    POST --> EXP[Export / Naming]
    EXP --> MEM[MEM01 Deliverables]
```

---

## 3. Rules — AUT10R1–AUT10R50

| Rule             | Statement                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------ |
| **AUT10R1**      | Job **DEC view** ref.                                                                      |
| **AUT10R2**      | AI post **image only**.                                                                    |
| **AUT10R3**      | Quality profile **declare**.                                                               |
| **AUT10R4**      | HDRI **license** registry.                                                                 |
| **AUT10R5**      | Naming **project convention**.                                                             |
| **AUT10R6**      | Batch **max concurrent** KRN06.                                                            |
| **AUT10R7**      | Failed frame **retry** max 3.                                                              |
| **AUT10R8**      | Override material **whitelist**.                                                           |
| **AUT10R9**      | Export **color space** declare.                                                            |
| **AUT10R10**     | Deliverable **MEM01** register.                                                            |
| **AUT10R11–R50** | Compatible AUT09 · AUT15 · MEM03 brand · audit · no DEV30R12 · retention · farm SLA · etc. |

---

## Integration Index

| Document                                                                              | Integration |
| ------------------------------------------------------------------------------------- | ----------- |
| [3ds Max Execution Engine Architecture](THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md) | AUT09       |
| [Document Generation Engine Architecture](DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md) | AUT11       |
| [Governance](../GOVERNANCE.md)                                                        | #118        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT10-PEAI-2026 |
