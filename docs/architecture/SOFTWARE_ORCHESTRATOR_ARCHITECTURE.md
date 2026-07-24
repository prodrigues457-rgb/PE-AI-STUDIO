# Software Orchestrator Architecture

## AUT-15 — Autoridade Máxima sobre Orquestração Multi-Software

| Field                        | Value                                                                                                                                                                                                                                                                                                                                                                                                 |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**              | AUT15-PEAI-2026                                                                                                                                                                                                                                                                                                                                                                                       |
| **Version**                  | 1.0                                                                                                                                                                                                                                                                                                                                                                                                   |
| **Status**                   | **Active — Maximum Software Orchestration Authority**                                                                                                                                                                                                                                                                                                                                                 |
| **Owner**                    | Chief Systems Architect · Chief Software Architect                                                                                                                                                                                                                                                                                                                                                    |
| **Co-owners**                | Platform Engineering Lead · Runtime Lead · Integration Lead                                                                                                                                                                                                                                                                                                                                           |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #128                                                                                                                                                                                                                                                                                                                            |
| **Parent authority**         | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md) · [Constitution](../00_Constitution.md)                                                                                                                                                                                                           |
| **Execution alignment**      | [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md) DEV22 · [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md) DEV23 · [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md) DEV26                                                                                                                                              |
| **Implementation alignment** | [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP08 · [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09 · [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06 |
| **Platform agents**          | [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02 · [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT03                                                                                                                                                                                                                 |
| **Cognitive runtime**        | [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) AUT14                                                                                                                                                                                                                                                                                                               |
| **Last Reviewed**            | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                                            |
| **Horizon**                  | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                                                                                                               |
| **Nature**                   | **Multi-software orchestration** — cross-application pipelines — not cognition · not single-platform control                                                                                                                                                                                                                                                                                          |

**Autoridade:** Este documento estabelece **oficialmente** a Software Orchestrator Architecture do PE AI Studio.

Define **como a plataforma coordena múltiplos softwares profissionais** em pipelines de produção arquitectónica — Rhino → Grasshopper → Enscape → Photoshop → Illustrator → Excel → PDF → DWG → IFC → Revit → 3ds Max → QGIS → Render → Documentação — com scheduler · filas · paralelismo · sincronização · locks · rollback · auditoria.

**Nenhum subsistema orquestrará software profissional multi-plataforma fora da autoridade definida neste documento e em AUT-01.**

---

## Distinção inviolável

| Documento                                                                                 | Pergunta                                           | Escopo                                      |
| ----------------------------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------- |
| **Software Orchestrator (este doc)**                                                      | _Como coordenar múltiplos softwares num pipeline?_ | Scheduler · queue · sync · handoffs — AUT15 |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                 | _Como funciona execução autônoma genérica?_        | AEC · AESM · limits — AUT01                 |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)             | _Como operar Rhino?_                               | AUT-RH — AUT02                              |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) | _Como operar Grasshopper?_                         | AUT-GH — AUT03                              |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)         | _Como inferir com OpenAI?_                         | OCR — AUT14                                 |
| [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md)              | _Como executar tasks do grafo?_                    | TEX Graph — DEV22                           |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md)      | _Quem executa cada task?_                          | Agent assignment — DEV23                    |
| [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md)                          | _Como compor processos?_                           | WFG — DEV26                                 |
| OS shell scripts ad-hoc                                                                   | _Automação directa SO?_                            | **Forbidden** — AUT15R1                     |

**Regra de fronteira:** AUT15 **orquestra** pipelines cross-software. AUT02/03 **operam** plataforma individual. IMP08 **executa** tasks. IMP09 **atribui** agentes. AUT15 **nunca** substitui Command Engines.

---

## Princípio Fundamental

Um estúdio de arquitectura não vive num único programa.

Modela no **Rhino**. Parametriza no **Grasshopper**. Renderiza no **Enscape** ou **3ds Max**. Trata imagens no **Photoshop** e **Illustrator**. Calcula no **Excel**. Entrega **PDF** · **DWG** · **IFC**. Coordena **Revit**. Analisa no **QGIS**. Documenta.

O **Software Orchestrator (SOR)** reproduz este fluxo de produção — com filas, dependências, handoffs de ficheiros e rollback — como um pipeline manager experiente.

> _"O Software Orchestrator transforma um plano de entrega multi-software num pipeline determinístico, observável e reversível — nunca numa sequência frágil de scripts soltos."_

---

## 1. Architecture Overview

### 1.1 Orchestrator identity

| Field            | Value                                           |
| ---------------- | ----------------------------------------------- |
| **Component ID** | `SOR` — Software Orchestrator                   |
| **Graph schema** | `SOR_*`                                         |
| **Parent cycle** | AUT01 AEC — orchestration layer                 |
| **Downstream**   | AUT02 · AUT03 · platform adapters · render farm |

### 1.2 Registered software catalog

| ID         | Software          | Agent / Adapter  | Primary I/O      |
| ---------- | ----------------- | ---------------- | ---------------- |
| **SW-RH**  | Rhino             | AUT-RH · DEV06   | `.3dm`           |
| **SW-GH**  | Grasshopper       | AUT-GH · DEV16   | `.gh`            |
| **SW-EN**  | Enscape           | Render adapter   | `.png` · `.exe`  |
| **SW-PS**  | Photoshop         | Creative adapter | `.psd` · `.png`  |
| **SW-AI**  | Illustrator       | Creative adapter | `.ai` · `.pdf`   |
| **SW-XL**  | Excel             | Office adapter   | `.xlsx`          |
| **SW-PDF** | PDF pipeline      | Doc adapter      | `.pdf`           |
| **SW-DWG** | AutoCAD / DWG     | CAD adapter      | `.dwg`           |
| **SW-IFC** | IFC export/import | BIM adapter      | `.ifc`           |
| **SW-RVT** | Revit             | BIM adapter      | `.rvt`           |
| **SW-MAX** | 3ds Max           | Viz adapter      | `.max`           |
| **SW-GIS** | QGIS              | GIS adapter      | `.qgz`           |
| **SW-RND** | Generic render    | Farm adapter     | frames · `.mp4`  |
| **SW-DOC** | Documentation     | Doc gen adapter  | reports · sheets |

**AUT15R2:** New software **must** register in SOR catalog before pipeline use.

### 1.3 Component stack

| Component                | Responsibility          |
| ------------------------ | ----------------------- |
| **Orchestrator Kernel**  | Pipeline lifecycle      |
| **Scheduler**            | When to run what        |
| **Execution Queue**      | Ordered · priority jobs |
| **Dependency Resolver**  | Cross-software DAG      |
| **Parallel Coordinator** | Concurrent safe tasks   |
| **Sync Manager**         | Context · file handoffs |
| **Lock Manager**         | Exclusive resources     |
| **Timeout Controller**   | Per-step · per-pipeline |
| **Retry Policy Engine**  | Step · pipeline retries |
| **Rollback Controller**  | Pipeline-level undo     |
| **State Machine**        | SOR states — §11        |
| **Monitor · Telemetry**  | Health · progress       |
| **Audit Emitter**        | SOR Audit Package       |

### 1.4 Official graph

```mermaid
flowchart TB
    subgraph AUT15["Software Orchestrator SOR"]
        SCH[Scheduler]
        Q[Execution Queue]
        DEP[Dependency Resolver]
        PAR[Parallel Coordinator]
        SYNC[Sync Manager]
        LOCK[Lock Manager]
        SM[State Machine]
    end

    subgraph Agents["Platform Agents"]
        RH[AUT-RH Rhino]
        GH[AUT-GH Grasshopper]
        BIM[Revit · IFC]
        VIZ[Enscape · Max]
        CRE[PS · AI]
        GIS[QGIS]
        DOC[Documentation]
    end

    PLAN[Published Plan IMP07] --> SCH
    SCH --> Q --> DEP
    DEP --> PAR & SYNC
    SYNC --> LOCK
    PAR --> RH & GH & BIM & VIZ & CRE & GIS & DOC
    SM --> SCH
```

---

## 2. Scheduler

### 2.1 Scheduling policies

| Policy              | Use                                         |
| ------------------- | ------------------------------------------- |
| **Sequential**      | Strict pipeline — default for file handoffs |
| **Parallel tier**   | Independent branches — same tier            |
| **Resource-aware**  | GPU · license · RAM availability            |
| **Priority**        | Client deadline · human-initiated           |
| **Cron / deferred** | Off-hours render · batch                    |
| **Event-triggered** | File watcher · webhook completion           |

### 2.2 Schedule contract

```yaml
schedule_entry:
    pipeline_id: SOR-PL-{uuid}
    step_id: SOR-ST-{uuid}
    software_id: SW-RH
    agent_id: AUT-RH
    priority: 1-10
    earliest_start: ISO8601
    resource_requirements:
        gpu: false
        ram_gb: 8
    depends_on: [SOR-ST-prev]
```

**AUT15R3:** Scheduler **never** starts step until dependencies satisfied + locks acquired.

---

## 3. Execution Queue

| Queue type        | Scope                        |
| ----------------- | ---------------------------- |
| **Global**        | Cross-project — fair share   |
| **Project**       | Single project pipeline      |
| **Software**      | Per SW-* instance pool       |
| **Priority lane** | Human Review · client urgent |

### Queue operations

| Op              | Behavior                         |
| --------------- | -------------------------------- |
| **Enqueue**     | Validate DAG · reserve resources |
| **Dequeue**     | Scheduler picks head eligible    |
| **Requeue**     | After retry · backoff            |
| **Dead letter** | Max retries exceeded             |
| **Cancel**      | Propagate to running step        |

**AUT15R4:** Queue **FIFO within priority tier** — deterministic ordering.

---

## 4. Parallel Tasks

| Parallelism class          | Example                                      |
| -------------------------- | -------------------------------------------- |
| **P0 — None**              | Rhino + same `.3dm` write                    |
| **P1 — Read parallel**     | Multiple exports from frozen snapshot        |
| **P2 — Software parallel** | Enscape render + Excel calc — different apps |
| **P3 — Farm parallel**     | Render frames · generative batch             |
| **P4 — Pipeline parallel** | Independent deliverable streams              |

### Parallel rules

**AUT15R5:** P0 **forbidden** — same mutable file · same software instance without lock.

**AUT15R6:** Parallel steps **must** declare isolation class in pipeline manifest.

---

## 5. Dependencies

### 5.1 Dependency types

| Type         | Example                              |
| ------------ | ------------------------------------ |
| **File**     | `.3dm` → `.gh` bake → Enscape        |
| **Data**     | Excel area table → GH number sliders |
| **Process**  | GH solution complete → export DWG    |
| **Version**  | IFC v4 before Revit link             |
| **Human**    | L5 approval before client PDF        |
| **External** | Render farm job complete             |

### 5.2 Pipeline DAG example

```
Rhino (model base)
    → Grasshopper (parametric)
        → Enscape (visualization)
        → 3ds Max (high-end render)
    → DWG export
    → IFC export
        → Revit (coordination)
    → Excel (areas schedule)
    → Documentation (report)
    → PDF deliverable
```

```mermaid
flowchart TD
    RH[Rhino SW-RH] --> GH[Grasshopper SW-GH]
    GH --> EN[Enscape SW-EN]
    GH --> MAX[3ds Max SW-MAX]
    GH --> DWG[DWG SW-DWG]
    GH --> IFC[IFC SW-IFC]
    IFC --> RVT[Revit SW-RVT]
    RH --> XL[Excel SW-XL]
    EN --> PS[Photoshop SW-PS]
    PS --> AI[Illustrator SW-AI]
    AI --> PDF[PDF SW-PDF]
    XL --> DOC[Documentation SW-DOC]
    PDF --> DOC
```

**AUT15R7:** Circular dependencies **forbidden** — DAG validation at enqueue.

---

## 6. Synchronization

### 6.1 Sync mechanisms

| Mechanism          | Use                             |
| ------------------ | ------------------------------- |
| **File handoff**   | Canonical path · hash verify    |
| **Context bundle** | DEV07 · DEV15 synced state      |
| **Event signal**   | Step completed · artifact ready |
| **Barrier**        | Wait all parallel branches      |
| **Snapshot seal**  | Immutable intermediate          |

### 6.2 Handoff contract

```yaml
handoff:
    from_step: SOR-ST-001
    to_step: SOR-ST-002
    artifacts:
        - path: project/intermediate/model_v3.3dm
          hash: sha256
          mime: application/x-rhino3d
    context_ref: CTX-{uuid}
    sealed_at: ISO8601
```

**AUT15R8:** Handoff **must** verify hash before downstream start.

---

## 7. Context Sharing

| Context type          | Scope                 | Storage                 |
| --------------------- | --------------------- | ----------------------- |
| **Project context**   | All steps in pipeline | IMP11 · DEV07/15        |
| **Step context**      | Single step I/O       | SOR step record         |
| **Shared variables**  | Area · units · naming | Project Brain read-only |
| **Artifact registry** | All produced files    | SOR manifest            |

**AUT15R9:** Context sharing **never** crosses project boundary — AUT01R14 aligned.

**AUT15R10:** Mutable shared context **requires** lock — §8.

---

## 8. Locks

| Lock type         | Scope                                     |
| ----------------- | ----------------------------------------- |
| **File lock**     | Single writer per file path               |
| **Software lock** | One orchestrated session per app instance |
| **GPU lock**      | Render · Enscape · Max                    |
| **License lock**  | Floating license slots                    |
| **Project lock**  | Exclusive destructive pipeline            |

### Lock policy

| Rule                      | Detail                           |
| ------------------------- | -------------------------------- |
| **Acquire before mutate** | Mandatory                        |
| **Timeout**               | Default 30 min · configurable    |
| **Deadlock detect**       | Cycle in lock graph → fail       |
| **Release**               | Always in finally — even on fail |

**AUT15R11:** Lock timeout → step Failed · release all · audit.

---

## 9. Timeouts

| Scope                  | Default |
| ---------------------- | ------- |
| **Step — interactive** | 30 min  |
| **Step — render**      | 4 h     |
| **Step — export**      | 15 min  |
| **Pipeline total**     | 24 h    |
| **Lock wait**          | 10 min  |
| **Handoff poll**       | 5 min   |

**AUT15R12:** Timeout **must** cancel child process gracefully · checkpoint before kill when possible.

---

## 10. Retries

| Failure                      | Retry                         |
| ---------------------------- | ----------------------------- |
| **Transient software crash** | 2 retries · same step         |
| **Handoff hash mismatch**    | 1 retry · regenerate upstream |
| **Render farm timeout**      | 1 retry · new slot            |
| **License unavailable**      | Backoff queue                 |
| **Lock timeout**             | 0 retry — escalate            |

**AUT15R13:** Max 3 step retries · max 1 full pipeline retry — AUT01R6 aligned.

---

## 11. Rollback

| Level                        | Scope                                |
| ---------------------------- | ------------------------------------ |
| **R1 — Step rollback**       | AUT02/03 undo · DEV06/16 transaction |
| **R2 — Handoff revert**      | Restore previous artifact version    |
| **R3 — Pipeline checkpoint** | Restore SOR-CP-n                     |
| **R4 — Full abort**          | Initial baseline · Failed terminal   |

**AUT15R14:** Checkpoint **mandatory** before irreversible cross-software handoff (IFC publish · client PDF).

**AUT15R15:** Rollback order **reverse DAG** — downstream first.

---

## 12. State Machine

| State               | Description                  |
| ------------------- | ---------------------------- |
| **Idle**            | No active pipeline           |
| **Scheduled**       | Enqueued · waiting resources |
| **Running**         | At least one step active     |
| **Waiting**         | Dependency · lock · human    |
| **Synchronizing**   | Handoff in progress          |
| **ParallelRunning** | Multiple steps active        |
| **StepFailed**      | Recoverable failure          |
| **RollingBack**     | Rollback active              |
| **Paused**          | Human · policy hold          |
| **HumanReview**     | Gate — L5 · client           |
| **Completed**       | All steps · validation pass  |
| **Failed**          | Terminal failure             |

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Scheduled : enqueue
    Scheduled --> Running : resources_ok
    Running --> Synchronizing : handoff
    Running --> ParallelRunning : parallel_tier
    Running --> Waiting : blocked
    Waiting --> Running : unblocked
    Running --> StepFailed : error
    StepFailed --> Running : retry
    StepFailed --> RollingBack : rollback
    RollingBack --> Running : restored
    StepFailed --> HumanReview : escalate
    Running --> Paused : pause
    Paused --> Running : resume
    Running --> Completed : all_pass
    StepFailed --> Failed : exhausted
    HumanReview --> Running : approved
    Completed --> Idle
    Failed --> Idle
```

**AUT15R16:** State transitions **logged** — AUT01R5 aligned.

---

## 13. Monitoring

| Monitor               | Signal                     |
| --------------------- | -------------------------- |
| **Pipeline progress** | Steps done / total         |
| **Step heartbeat**    | Last activity timestamp    |
| **Software health**   | Process alive · responsive |
| **Queue depth**       | Backlog per SW-*           |
| **Lock contention**   | Wait time                  |
| **Handoff latency**   | Seal → verify duration     |
| **SLA tracker**       | Deadline proximity         |

| Alert        | Threshold          |
| ------------ | ------------------ |
| Step stalled | No heartbeat 5 min |
| Queue depth  | > 50 project jobs  |
| Pipeline SLA | < 2 h to deadline  |

---

## 14. Telemetry

| Metric                     | Tags                       |
| -------------------------- | -------------------------- |
| `sor_pipeline_duration`    | project_id · pipeline_type |
| `sor_step_duration`        | software_id · step_type    |
| `sor_handoff_latency`      | from_sw · to_sw            |
| `sor_retry_count`          | step_id                    |
| `sor_parallel_utilization` | tier                       |
| `sor_lock_wait_ms`         | resource_type              |

Export: ENG10 Observability · OpenTelemetry compatible.

---

## 15. Logging

| Layer                 | Content                        |
| --------------------- | ------------------------------ |
| **L1 — Pipeline log** | Enqueue · state · complete     |
| **L2 — Step log**     | Start · end · software · agent |
| **L3 — Handoff log**  | Artifacts · hashes             |
| **L4 — Lock log**     | Acquire · release · timeout    |
| **L5 — Retry log**    | Attempt · reason               |
| **L6 — Rollback log** | Level · scope                  |

Every entry: `correlation_id` · `pipeline_id` · `step_id` — AUT01R17 aligned.

**AUT15R17:** Logging **cannot be disabled** during orchestrated pipelines — AUT01R15.

---

## 16. Audit

### SOR Audit Package

| Artefact                 | Content                 |
| ------------------------ | ----------------------- |
| **Pipeline Manifest**    | DAG · steps · software  |
| **Schedule Record**      | Timing · priorities     |
| **Execution Timeline**   | All state transitions   |
| **Handoff Index**        | Artifacts · hashes      |
| **Lock Record**          | Contention events       |
| **Retry Index**          | All attempts            |
| **Rollback Record**      | If any                  |
| **Deliverable Register** | Final outputs           |
| **Compliance**           | AUT15R1–R30 attestation |

Links to AUT01 AAP · AUT02/03 RAH/GAH audits via `correlation_id`.

---

## 17. Performance

| Optimization                | Application                               |
| --------------------------- | ----------------------------------------- |
| **Pipeline template reuse** | Standard deliverable types                |
| **Warm software pool**      | Pre-launch Rhino · GH                     |
| **Snapshot exports**        | Parallel from sealed state                |
| **Render farm offload**     | SW-RND queue                              |
| **Skip idle software**      | Close app after step · relaunch on demand |
| **Batch similar steps**     | Multiple PDFs one Photoshop session       |

| Budget            | Default             |
| ----------------- | ------------------- |
| Pipeline overhead | < 5% total duration |
| Handoff verify    | < 30s per artifact  |
| Scheduler tick    | 1s resolution       |

---

## 18. Memory

| Control                     | Policy                    |
| --------------------------- | ------------------------- |
| **Per-software RAM budget** | Declared in catalog       |
| **Concurrent render cap**   | GPU memory aware          |
| **Artifact staging disk**   | Max project quota         |
| **Queue entry limit**       | 100 pending steps/project |
| **Context bundle size**     | Trim per AUT14/IMP11      |

**AUT15R18:** Memory pressure → pause pipeline · checkpoint · Human Review.

---

## 19. Mermaid — Full Production Pipeline

```mermaid
sequenceDiagram
    participant SOR as Software Orchestrator
    participant RH as AUT-RH
    participant GH as AUT-GH
    participant EN as Enscape
    participant PS as Photoshop
    participant DOC as Documentation

    SOR->>RH: Step 1 model
    RH-->>SOR: handoff .3dm
    SOR->>GH: Step 2 parametric
    GH-->>SOR: handoff baked + .gh
    par Parallel tier
        SOR->>EN: Step 3a render
        EN-->>SOR: handoff .png
    and
        SOR->>GH: Step 3b export DWG
        GH-->>SOR: handoff .dwg
    end
    SOR->>PS: Step 4 post-prod
    PS-->>SOR: handoff .psd
    SOR->>DOC: Step 5 documentation
    DOC-->>SOR: deliverable PDF
    SOR->>SOR: Completed + Audit
```

---

## 20. Rules — AUT15R1–AUT15R30

| Rule         | Statement                                                                    |
| ------------ | ---------------------------------------------------------------------------- |
| **AUT15R1**  | Ad-hoc OS shell orchestration **forbidden** — SOR only.                      |
| **AUT15R2**  | New software **must** register in SOR catalog.                               |
| **AUT15R3**  | Scheduler **never** starts step until deps + locks satisfied.                |
| **AUT15R4**  | Queue **FIFO within priority tier**.                                         |
| **AUT15R5**  | Parallel write same mutable file **forbidden**.                              |
| **AUT15R6**  | Parallel steps **must** declare isolation class.                             |
| **AUT15R7**  | Circular pipeline dependencies **forbidden**.                                |
| **AUT15R8**  | Handoff **must** verify artifact hash.                                       |
| **AUT15R9**  | Context **never** crosses project without authorization.                     |
| **AUT15R10** | Mutable shared context **requires** lock.                                    |
| **AUT15R11** | Lock timeout → Failed · release · audit.                                     |
| **AUT15R12** | Timeout **must** graceful cancel + checkpoint when possible.                 |
| **AUT15R13** | Max 3 step retries · 1 pipeline retry — AUT01R6.                             |
| **AUT15R14** | Checkpoint before irreversible cross-software handoff.                       |
| **AUT15R15** | Rollback **reverse DAG** order.                                              |
| **AUT15R16** | State transitions **logged** — AUT01R5.                                      |
| **AUT15R17** | Logging **cannot be disabled** — AUT01R15.                                   |
| **AUT15R18** | Memory pressure → pause · Human Review.                                      |
| **AUT15R19** | Client deliverable steps → Human Review unless T4 policy.                    |
| **AUT15R20** | SOR **never** bypasses AUT02/03/Command Engines.                             |
| **AUT15R21** | IFC · RVT publish → Human Review L5.                                         |
| **AUT15R22** | Render farm jobs **must** track external job id.                             |
| **AUT15R23** | Failed pipeline **must** seal SOR Audit before Idle.                         |
| **AUT15R24** | Pipeline manifest **immutable** after start — amend = new pipeline.          |
| **AUT15R25** | OCR/AUT14 **never** schedules pipelines directly — IMP07/AUT01 only.         |
| **AUT15R26** | Creative adapters (PS/AI) **no** network without policy.                     |
| **AUT15R27** | Excel automation **read-only** client files unless authorized.               |
| **AUT15R28** | QGIS pipeline **must** preserve CRS metadata in handoff.                     |
| **AUT15R29** | Documentation step **must** cite artifact registry sources.                  |
| **AUT15R30** | AUT15 **fully compatible** with AUT01 — SOR executes within AUT01 authority. |

**Status:** Frozen — public Software Orchestrator contract changes require EDR + AUT15 amendment.

---

## 21. Compatibility with AUT-01

| AUT01 concept       | AUT15 implementation                             |
| ------------------- | ------------------------------------------------ |
| **AEC cycle**       | SOR implements multi-software operational phases |
| **AESM states**     | SOR state machine specializes §12                |
| **Autonomy tiers**  | Pipeline policies respect T0–T4                  |
| **Checkpoints**     | SOR-CP-* at handoffs — §11                       |
| **Rollback R1–R4**  | Extended pipeline rollback — §10                 |
| **Tool invocation** | Steps delegate to IMP10 · AUT02/03               |
| **Audit AAP**       | SOR Audit extends AAP                            |
| **AUT01R1–R20**     | Extended by AUT15R1–R30                          |

**Declaration:** AUT15 is the **multi-software coordination layer** within AUT01. Single-platform ops remain AUT02/03. Cognition remains AUT14/RA/DOC01.

---

## 22. Integration Index

| Document                                                                                                                            | Integration                      |
| ----------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                                           | Parent — AUT01                   |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                                       | SW-RH steps — AUT02              |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                           | SW-GH steps — AUT03              |
| [OpenAI Cognitive Runtime Architecture](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                                   | Planning input — AUT14           |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                                         | Strategy source — DEC01          |
| [Capability Routing Architecture](CAPABILITY_ROUTING_ARCHITECTURE.md)                                                               | Pipeline blueprint input — DEC07 |
| [Workflow Architecture](../development/WORKFLOW_ARCHITECTURE.md)                                                                    | Process composition — DEV26      |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                                                    | Pipeline source — DEV21          |
| [Task Execution Architecture](../development/TASK_EXECUTION_ARCHITECTURE.md)                                                        | Step execution — DEV22           |
| [Agent Coordination Architecture](../development/AGENT_COORDINATION_ARCHITECTURE.md)                                                | Agent assignment — DEV23         |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | IMP06                            |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | IMP08                            |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | IMP09                            |
| [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md)                                                          | Telemetry — ENG10                |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                 | #128                             |
| [Governance](../GOVERNANCE.md)                                                                                                      | Documentation hierarchy #74      |

---

## 23. Epilogue

Software Orchestrator não é um batch file glorificado. É a **coluna vertebral da produção multi-software** — o que permite ao PE AI Studio entregar do modelo Rhino ao PDF cliente, passando por Grasshopper, render, tratamento gráfico e documentação, sem perder fio, ficheiro ou responsabilidade.

> _"O Software Orchestrator coordena o estúdio digital completo — cada software no momento certo, cada handoff verificado, cada falha reversível."_

---

## Document History

| Version | Date       | Author                                     | Changes                                                      |
| ------- | ---------- | ------------------------------------------ | ------------------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief Systems Architect · Integration Lead | Initial Software Orchestrator Architecture — AUT15-PEAI-2026 |

**Retention:** Permanent — software orchestration governance record.
