# Rhino Execution Engine Architecture

## AUT-04 — Autoridade Máxima sobre Execução Rhino

| Field                  | Value                                                                                                                                                                           |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**        | AUT04-PEAI-2026                                                                                                                                                                 |
| **Version**            | 1.0                                                                                                                                                                             |
| **Status**             | **Active — Maximum Rhino Execution Authority**                                                                                                                                  |
| **Owner**              | Chief Systems Architect · Rhino Lead                                                                                                                                            |
| **Co-owners**          | Platform Engineering Lead · Runtime Lead                                                                                                                                        |
| **Issued under**       | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #166                                                                                                      |
| **Implements**         | **POST-IT 04** · **POST-IT 11** · **POST-IT 12** — Rhino Execution Domain                                                                                                       |
| **Parent authority**   | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01                                                                                                 |
| **Agent alignment**    | [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02                                                                                             |
| **Kernel alignment**   | [Agent Orchestrator Kernel Architecture](AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md) KRN02 · [Execution Graph Kernel Architecture](EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md) KRN04 |
| **Decision alignment** | [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) DEC02                                                                               |
| **Memory alignment**   | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01                                                                                                             |
| **DEV alignment**      | [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md) DEV06                                                                                  |
| **Last Reviewed**      | 2026-07-23                                                                                                                                                                      |
| **Horizon**            | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                         |
| **Nature**             | **Rhino execution engine** — command pipeline · transactions — **never architectural decisions**                                                                                |

**Autoridade:** Formaliza **execução autônoma no Rhino**. AUT04 **nunca toma decisões arquitectónicas** — executa comandos **aprovados por DEC** e **orquestrados por KRN**.

---

## Distinção inviolável

| Documento                                                                                   | Escopo                                        |
| ------------------------------------------------------------------------------------------- | --------------------------------------------- |
| **AUT04 (este doc)**                                                                        | Rhino command execution · pipeline · recovery |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)               | Agent workflow · validation — AUT02           |
| [Rhino Command Engine Architecture](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)    | DEV implementation — DEV06                    |
| [Architectural Decision Engine Architecture](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) | Decisions — DEC02                             |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)           | Inference — AUT14                             |

**Regra de fronteira:** DEC **aprova** · KRN **orquestra** · AUT04 **executa** · AUT02 **coordena** comportamento de modelador.

---

## Princípio Arquitetural Oficial

> _"AUT04 não pensa — executa. Toda geometria nasce de comando validado, transaccionado e reversível."_

---

## 1. Execution Stack (`AUT_RH_*`)

| Layer     | Component                            | Schema       |
| --------- | ------------------------------------ | ------------ |
| API       | Rhino API · RhinoCommon              | `AUT_RH-API` |
| Pipeline  | Command Pipeline · Validation        | `AUT_RH-CMD` |
| Geometry  | Curves · Surfaces · Solids · Meshes  | `AUT_RH-GEO` |
| Model     | Selection · Layers · Blocks · Groups | `AUT_RH-MOD` |
| Transform | Move · Rotate · Scale · Mirror       | `AUT_RH-XFM` |
| History   | Undo · Redo · Transaction Model      | `AUT_RH-TXN` |
| Queue     | Execution Queue · Error Recovery     | `AUT_RH-QUE` |
| Context   | Execution Context · Version compat   | `AUT_RH-CTX` |

**AUT04R1:** AUT04 **forbidden** from architectural interpretation — DEC02 owns decisions.

**AUT04R2:** Every command **must** carry DEC approval ref or sealed operation spec.

**AUT04R3:** All mutations **within** Rhino transaction — commit or rollback atomic.

---

## 2. Command Pipeline

```
KRN04 graph node → AUT04 validate → queue → transaction open
    → RhinoCommon execute → validate geometry → commit/rollback
    → MEM01 append MEM_HIST → audit
```

| Stage          | Responsibility                                |
| -------------- | --------------------------------------------- |
| **Validation** | Schema · args · target objects · layer policy |
| **Queue**      | FIFO per document · priority override KRN06   |
| **Execute**    | DEV06 adapter only — no direct plugin SDK     |
| **Recover**    | Undo stack · checkpoint MEM_CHK               |

**AUT04R4:** Direct RhinoCommon from cognition **forbidden** — AUT04 pipeline only.

**AUT04R5:** Command without execution context **rejected**.

---

## 3. Geometry · Model Operations

| Operation class | Types                          | Notes                         |
| --------------- | ------------------------------ | ----------------------------- |
| Create          | Curve · Surface · Solid · Mesh | Layer assign mandatory        |
| Edit            | Trim · Split · Join · Boolean  | Pre-validate manifold         |
| Select          | Object · sub-object · filter   | Log selection signature       |
| Organize        | Layer · Block · Group          | AUT02 policy inherit          |
| Transform       | Xform stack                    | Preserve history when enabled |
| I/O             | Import · export hooks          | Handoff AUT11 when document   |

**AUT04R6:** Boolean on open polysurface → validate or block.

**AUT04R7:** Layer create **must** use project layer table MEM03/DES policy.

---

## 4. Undo/Redo · Error Recovery

| Mechanism        | Rule                                            |
| ---------------- | ----------------------------------------------- |
| Undo stack       | Max depth configurable · default 100            |
| Transaction nest | Max depth 8                                     |
| Error            | Rollback current transaction · enqueue recovery |
| Checkpoint       | MEM01 MEM_CHK before destructive batch          |

**AUT04R8:** Failed command **must not** leave partial commit.

**AUT04R9:** Max 5 auto-recovery attempts — then Human Review.

---

## 5. Rhino Version Compatibility

| Rhino      | Support                                   |
| ---------- | ----------------------------------------- |
| 8.x        | Primary                                   |
| 7.x        | Read + limited write — declare capability |
| 9+ preview | Feature flag only                         |

**AUT04R10:** Version mismatch → block write · allow read-only audit.

---

## 6. Mermaid

```mermaid
flowchart TB
    DEC[DEC02 Approved Command] --> KRN[KRN02/04 Orchestration]
    KRN --> AUT04[AUT-04 Rhino Execution]
    subgraph Pipeline["Command Pipeline"]
        VAL[Validation]
        QUE[Execution Queue]
        TXN[Transaction]
        RC[RhinoCommon]
    end
    AUT04 --> VAL --> QUE --> TXN --> RC
    RC --> MEM[MEM01 History]
    AUT02[AUT02 Agent] -.->|coordinates| AUT04
    DEV06[DEV06 Command Engine] --> RC
```

---

## 7. Rules — AUT04R1–AUT04R50

| Rule         | Statement                                               |
| ------------ | ------------------------------------------------------- |
| **AUT04R1**  | No architectural decisions — DEC only.                  |
| **AUT04R2**  | Command **requires** DEC ref or sealed spec.            |
| **AUT04R3**  | Mutations **atomic** transaction.                       |
| **AUT04R4**  | No direct RhinoCommon outside pipeline.                 |
| **AUT04R5**  | Execution context **mandatory**.                        |
| **AUT04R6**  | Boolean **validate** open polys.                        |
| **AUT04R7**  | Layer **project table** policy.                         |
| **AUT04R8**  | Failed **no partial** commit.                           |
| **AUT04R9**  | Max 5 recovery → Human Review.                          |
| **AUT04R10** | Version mismatch **block write**.                       |
| **AUT04R11** | KRN04 **owns** graph scheduling.                        |
| **AUT04R12** | KRN08 **injects** execution context.                    |
| **AUT04R13** | MEM01 **append** every commit.                          |
| **AUT04R14** | MEM_CHK **before** mass delete.                         |
| **AUT04R15** | AUT02 **may not** bypass validation.                    |
| **AUT04R16** | DEV06 **sole** adapter path.                            |
| **AUT04R17** | Queue **per document** isolate.                         |
| **AUT04R18** | Priority **KRN06** override logged.                     |
| **AUT04R19** | Selection **signature** audit.                          |
| **AUT04R20** | Block insert **name** registry.                         |
| **AUT04R21** | Group **immutable** id on create.                       |
| **AUT04R22** | Mesh **watertight** check optional flag.                |
| **AUT04R23** | Solid **volume** positive gate.                         |
| **AUT04R24** | Curve **degree** bounds declare.                        |
| **AUT04R25** | Surface **UV** domain log on fail.                      |
| **AUT04R26** | Transform **preserve** user data keys.                  |
| **AUT04R27** | Undo **disabled** forbidden in autonomous.              |
| **AUT04R28** | Macro replay **registry** only.                         |
| **AUT04R29** | Python script **sandbox** DEV06 policy.                 |
| **AUT04R30** | C# script **signed** PCM registry.                      |
| **AUT04R31** | Network **forbidden** in execution thread.              |
| **AUT04R32** | File I/O **AUT11** handoff only.                        |
| **AUT04R33** | AUT04 **compatible** DOC · INT · DES · DEC · KRN · MEM. |
| **AUT04R34** | AUT04 **does not alter** DEV30R12.                      |
| **AUT04R35** | Sprint 2 **normative only**.                            |
| **AUT04R36** | CI **schema** validate AUT_RH-CMD.                      |
| **AUT04R37** | Deterministic replay **same** snapshot.                 |
| **AUT04R38** | Parallel queue **forbidden** same doc.                  |
| **AUT04R39** | Plugin **KRN10** load before custom cmd.                |
| **AUT04R40** | Human L4 **destructive** batch gate.                    |
| **AUT04R41** | Promotional project **shorter** undo depth.             |
| **AUT04R42** | Event pavilion **time-box** scope.                      |
| **AUT04R43** | Export **MEM_SNAP** ref attach.                         |
| **AUT04R44** | Clash geom **AUT13** handoff not inline.                |
| **AUT04R45** | Render **AUT10** no geometry in AUT04.                  |
| **AUT04R46** | GH bake **AUT05** when parametric source.               |
| **AUT04R47** | Audit **permanent**.                                    |
| **AUT04R48** | Logging **cannot disable** autonomous.                  |
| **AUT04R49** | Recovery report **mandatory** on fail.                  |
| **AUT04R50** | Retention permanent — execution audit.                  |

---

## Integration Index

| Document                                                                                  | Integration          |
| ----------------------------------------------------------------------------------------- | -------------------- |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                 | Parent — AUT01       |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)             | Agent — AUT02        |
| [Grasshopper Execution Engine Architecture](GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md) | Bake handoff — AUT05 |
| [Validation Execution Engine Architecture](VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md)   | Post-exec — AUT13    |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)               | Pipeline — AUT15     |
| [Governance](../GOVERNANCE.md)                                                            | #112                 |

---

## Document History

| Version | Date       | Author                  | Changes                                          |
| ------- | ---------- | ----------------------- | ------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — AUT04-PEAI-2026 — POST-IT 04 · 11 · 12 |
