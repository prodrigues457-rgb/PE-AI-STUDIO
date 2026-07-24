# Sprint 05 — Grasshopper Execution

## SPR-05 — Execução Grasshopper

| Field                      | Value                                                                                                                   |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **Sprint ID**              | SPR05-PEAI-2026                                                                                                         |
| **Version**                | 1.0                                                                                                                     |
| **Status**                 | **Execution — Grasshopper Sprint Authority**                                                                            |
| **Owner**                  | Parametric Lead                                                                                                         |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #181                                              |
| **Architecture alignment** | [Grasshopper Execution Engine Architecture](../architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md) AUT05 · AUT03 |
| **Prerequisite**           | [Sprint 04 — Rhino Execution](SPRINT_04_RHINO_EXECUTION.md) SPR04                                                       |
| **Output**                 | **Parametric Definition Generation**                                                                                    |

**Autoridade:** Implementa **AUT05** — AI gera definições Grasshopper.

---

## 1. Objective

Implement Grasshopper — Data Trees · Components · Bake · Solver · Hops · Python · C#.

---

## 2. Packages

| Package            | Path                  |
| ------------------ | --------------------- |
| Grasshopper plugin | `plugins/grasshopper` |

---

## 3. Implement

Grasshopper API · Data Trees · Parameters · Components · Clusters · Bake pipeline → AUT04 · Solver · Hops · Python/C# components.

---

## 4. Acceptance Criteria

- [ ] AI **generates Grasshopper definitions**
- [ ] Bake routes through AUT04
- [ ] GDM delta before commit
- [ ] Solver bounded iterations

---

## 5. Mermaid

```mermaid
flowchart LR
    SPR04[SPR04 Rhino] --> SPR05[SPR-05 Grasshopper]
    SPR05 --> GH[plugins/grasshopper]
    GH --> DEF[.gh definitions]
    DEF --> BAKE[Bake → AUT04]
```

---

## 6. Rules — SPR05R1–SPR05R50

| Rule            | Statement                                                                          |
| --------------- | ---------------------------------------------------------------------------------- |
| **SPR05R1**     | AUT05 spec only — GDM delta mandatory.                                             |
| **SPR05R2–R50** | Compatible AUT03 · DES02 · DEV12–19 · bake AUT04 · registry scripts · audit · etc. |

---

## Integration Index

| Document                                                                                                  | Integration |
| --------------------------------------------------------------------------------------------------------- | ----------- |
| [Grasshopper Execution Engine Architecture](../architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md) | AUT05       |
| [Governance](../GOVERNANCE.md)                                                                            | #127        |

---

## Document History

| Version | Date       | Author          | Changes                   |
| ------- | ---------- | --------------- | ------------------------- |
| 1.0     | 2026-07-23 | Parametric Lead | Initial — SPR05-PEAI-2026 |
