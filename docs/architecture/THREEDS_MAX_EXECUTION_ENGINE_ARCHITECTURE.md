# 3ds Max Execution Engine Architecture

## AUT-09 — Autoridade Máxima sobre Execução Visualização 3ds Max

| Field                | Value                                                                                        |
| -------------------- | -------------------------------------------------------------------------------------------- |
| **Document ID**      | AUT09-PEAI-2026                                                                              |
| **Version**          | 1.0                                                                                          |
| **Status**           | **Active — Maximum 3ds Max Execution Authority**                                             |
| **Owner**            | Chief Systems Architect · Visualization Lead                                                 |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #171                   |
| **Parent authority** | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01              |
| **Render alignment** | [Render Pipeline Engine Architecture](RENDER_PIPELINE_ENGINE_ARCHITECTURE.md) AUT10          |
| **Last Reviewed**    | 2026-07-23                                                                                   |
| **Nature**           | **3ds Max execution** — scene · materials · render setup — **never architectural decisions** |

**Autoridade:** Executa operações de visualização — 3ds Max API · MAXScript · Python · scene graph · Corona · V-Ray · materials · cameras · lights · animation · rendering · asset tracking.

---

## 1. Max Operations (`AUT_MAX_*`)

| Domain    | Coverage                          |
| --------- | --------------------------------- |
| Scene     | Scene Graph · Asset Tracking      |
| Rendering | Corona · V-Ray · Cameras · Lights |
| Scripting | MAXScript · Python                |
| Animation | Timeline · Keys                   |

**AUT09R1:** Scene import **from** AUT04/AUT05/AUT06 handoff only — no ad-hoc paths.

**AUT09R2:** Render settings **preset** from AUT10 profile.

---

## 2. Mermaid

```mermaid
flowchart LR
    AUT04[AUT04 Rhino] --> IMP[Import]
    IMP --> AUT09[AUT-09 3ds Max]
    AUT09 --> SCENE[Scene Graph]
    SCENE --> AUT10[AUT-10 Render Pipeline]
    AUT10 --> OUT[Images]
```

---

## 3. Rules — AUT09R1–AUT09R50

| Rule             | Statement                                                                                        |
| ---------------- | ------------------------------------------------------------------------------------------------ |
| **AUT09R1**      | Import **handoff** only.                                                                         |
| **AUT09R2**      | Render **AUT10** preset.                                                                         |
| **AUT09R3**      | No design decisions.                                                                             |
| **AUT09R4**      | Material **library** project registry.                                                           |
| **AUT09R5**      | Camera **DEC-approved** view ref.                                                                |
| **AUT09R6**      | Light **preset** whitelist.                                                                      |
| **AUT09R7**      | MAXScript **signed** registry.                                                                   |
| **AUT09R8**      | Asset **relative** paths.                                                                        |
| **AUT09R9**      | Corona/V-Ray **engine** declare.                                                                 |
| **AUT09R10**     | Animation **frame range** spec bound.                                                            |
| **AUT09R11–R50** | Compatible AUT10 · AUT15 SOR · MEM01 · audit · no DEV30R12 · retention · batch farm queue · etc. |

---

## Integration Index

| Document                                                                      | Integration |
| ----------------------------------------------------------------------------- | ----------- |
| [Render Pipeline Engine Architecture](RENDER_PIPELINE_ENGINE_ARCHITECTURE.md) | AUT10       |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)   | AUT15       |
| [Governance](../GOVERNANCE.md)                                                | #117        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT09-PEAI-2026 |
