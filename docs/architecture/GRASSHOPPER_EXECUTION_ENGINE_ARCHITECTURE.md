# Grasshopper Execution Engine Architecture

## AUT-05 — Autoridade Máxima sobre Execução Paramétrica

| Field                 | Value                                                                                                              |
| --------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Document ID**       | AUT05-PEAI-2026                                                                                                    |
| **Version**           | 1.0                                                                                                                |
| **Status**            | **Active — Maximum Grasshopper Execution Authority**                                                               |
| **Owner**             | Chief Systems Architect · Parametric Lead                                                                          |
| **Issued under**      | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #167                                         |
| **Parent authority**  | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01                                    |
| **Agent alignment**   | [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT03                    |
| **Execution sibling** | [Rhino Execution Engine Architecture](RHINO_EXECUTION_ENGINE_ARCHITECTURE.md) AUT04                                |
| **DEV alignment**     | [Grasshopper Command Engine Architecture](../development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV16 · DEV12 |
| **Last Reviewed**     | 2026-07-23                                                                                                         |
| **Nature**            | **Parametric execution** — data trees · solver · bake — **never architectural decisions**                          |

**Autoridade:** Formaliza **execução paramétrica** — Grasshopper API · Rhino.Inside · solver · bake pipeline · integrações Galapagos · Wallacei · Ladybug · Honeybee.

---

## 1. Execution Domains (`AUT_GH_*`)

| Domain        | Coverage                             |
| ------------- | ------------------------------------ |
| API           | Grasshopper API · Rhino.Inside       |
| Data          | Data Trees · Parameters · Components |
| Structure     | Clusters · Groups                    |
| Scripts       | Python · C# Components · Hops        |
| Solver        | Dependency Graph · Solver Control    |
| Bake          | Bake Pipeline → AUT04                |
| Generative    | Galapagos · Wallacei                 |
| Environmental | Ladybug · Honeybee                   |

**AUT05R1:** AUT05 **forbidden** from design decisions — DEC02 only.

**AUT05R2:** Graph mutation **requires** GDM delta before commit.

---

## 2. Solver · Bake Pipeline

```
DEC approved → KRN04 node → AUT05 validate graph
    → resolve dependencies → run solution → validate outputs
    → bake via AUT04 when Rhino target
```

**AUT05R3:** Bake **must** route AUT04 when combined session.

**AUT05R4:** Solver loop **max iteration** bound mandatory.

---

## 3. Mermaid

```mermaid
flowchart LR
    DEC[DEC02] --> KRN[KRN04]
    KRN --> AUT05[AUT-05 GH Execution]
    AUT05 --> SOL[Solver]
    SOL --> BAKE[Bake Pipeline]
    BAKE --> AUT04[AUT-04 Rhino]
    AUT03[AUT03 Agent] -.-> AUT05
```

---

## 4. Rules — AUT05R1–AUT05R50

| Rule             | Statement                                                                                                                                                                                                                                                                                                                     |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **AUT05R1**      | No architectural decisions.                                                                                                                                                                                                                                                                                                   |
| **AUT05R2**      | GDM delta **before** commit.                                                                                                                                                                                                                                                                                                  |
| **AUT05R3**      | Bake **via** AUT04 combined session.                                                                                                                                                                                                                                                                                          |
| **AUT05R4**      | Loop **max iteration** bound.                                                                                                                                                                                                                                                                                                 |
| **AUT05R5**      | Tree path change **log** signature.                                                                                                                                                                                                                                                                                           |
| **AUT05R6**      | Implicit flatten **forbidden**.                                                                                                                                                                                                                                                                                               |
| **AUT05R7**      | Python/C# **registry** only.                                                                                                                                                                                                                                                                                                  |
| **AUT05R8**      | Hops URL **network policy**.                                                                                                                                                                                                                                                                                                  |
| **AUT05R9**      | Missing plugin → Failed not substitute.                                                                                                                                                                                                                                                                                       |
| **AUT05R10**     | Galapagos batch >1000 → Human Review.                                                                                                                                                                                                                                                                                         |
| **AUT05R11–R50** | Compatible AUT03 · DES02 · DEV12–19 · MEM04 · KRN · DEC · audit permanent · CI schema · deterministic replay · no DEV30R12 alter · retention permanent · Wallacei checkpoint · Ladybug read-only climate · Honeybee model ref · cluster semantic name · dead node policy · rollback preferred · version seal immutable · etc. |

---

## Integration Index

| Document                                                                                            | Integration  |
| --------------------------------------------------------------------------------------------------- | ------------ |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)           | AUT03        |
| [Rhino Execution Engine Architecture](RHINO_EXECUTION_ENGINE_ARCHITECTURE.md)                       | Bake — AUT04 |
| [Computational Design Intelligence Architecture](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | DES02        |
| [Governance](../GOVERNANCE.md)                                                                      | #113         |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT05-PEAI-2026 |
