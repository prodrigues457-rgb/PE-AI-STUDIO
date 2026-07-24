# Package Architecture

## ENG-03 — Autoridade Máxima sobre Packages

| Field                      | Value                                                                                                                                                 |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG03-PEAI-2026                                                                                                                                       |
| **Version**                | 1.0                                                                                                                                                   |
| **Status**                 | **Active — Maximum Package Authority**                                                                                                                |
| **Owner**                  | Chief Software Architect · Platform Engineering                                                                                                       |
| **Co-owners**              | CTO · Chief AI Architect                                                                                                                              |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #100                                                                            |
| **Parent authority**       | [Repository Architecture](REPOSITORY_ARCHITECTURE.md) ENG13 · [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01     |
| **Architecture alignment** | [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) AR01 · [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01 |
| **Contract registry**      | [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md)                                                                           |
| **Last Reviewed**          | 2026-07-23                                                                                                                                            |
| **Horizon**                | Permanent — new packages via ADR + registry update                                                                                                    |
| **Nature**                 | **Package layer** — registry, lifecycle, APIs, dependencies — no runtime execution                                                                    |

**Autoridade:** Este documento define **oficialmente todos os packages da plataforma** PE AI Studio.

Inventaria responsabilidades, ownership, dependências, APIs públicas e internas, lifecycle, build, testes e compatibilidade de **cada package oficial** — incluindo plataformas nativas actuais, planeadas e futuras.

**Nenhum package poderá existir fora deste registo.**

---

## Distinção inviolável

| Documento                                                        | Pergunta                                      | Escopo                              |
| ---------------------------------------------------------------- | --------------------------------------------- | ----------------------------------- |
| **Package Architecture (este doc)**                              | _Quais packages existem e como se comportam?_ | Registry · lifecycle · APIs — ENG03 |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)            | _Onde vivem fisicamente?_                     | Paths · namespaces — ENG13          |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) | _Como packages mapeiam cognição?_             | Cognitive alignment — DEV01         |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) | _Qual o núcleo cognitivo?_                    | SDK contracts — DEV02               |

---

## Princípio Arquitetural Oficial

> _"A Package Architecture estabelece o registo oficial de todos os packages do PE AI Studio, garantindo responsabilidade única, contratos explícitos, dependências acíclicas e rastreabilidade até a Architecture Release 1.0."_

---

## Official Package Graph

O **Package Graph (PKG Graph)** — node type `PKG_*`:

```
Architecture Release 1.0 (AR01)
    ↓
Engineering Governance (ENG01)
    ↓
Repository (ENG13)
    ↓
Package Architecture (ENG03)
    ↓
T0 Kernel → T1 Cognitive → T2 Domain → T3 Platform → T4 Apps
```

---

## 1. Mission

Definir **oficialmente todos os packages da plataforma** — inventariando responsabilidades, owners, dependências, APIs, lifecycle, build, testes e compatibilidade — como extensão governada da [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md).

---

## 2. Package Tiers

| Tier                    | Packages                                                                                      | Dependency rule                            |
| ----------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------ |
| **T0 Kernel**           | `shared`, `interfaces`, `events`, `logging`, `configuration`                                  | No upward deps                             |
| **T1 Cognitive Core**   | Core SDK modules, `runtime`, `memory`, `knowledge`, `reasoning`, `workflow`, `planning`       | T0 + interfaces only                       |
| **T2 Orchestration**    | Task Execution, Agent Coordination, Tool Invocation, Session, Conversation, Human Interaction | T1 via public API                          |
| **T3 Native Platform**  | Rhino, Grasshopper, Revit, Dynamo, Blender                                                    | T1–T2 via SDK · no cognitive logic in apps |
| **T4 Future Platforms** | Per DEV30R12 Compatibility Declaration                                                        | T1–T2 via SDK                              |
| **T5 Apps**             | `apps/*`                                                                                      | SDK + T3 only — thin hosts                 |

---

## 3. Master Registry

| Package                | Path                                                   | DEV/CA     | Tier | Owner                | Status         |
| ---------------------- | ------------------------------------------------------ | ---------- | ---- | -------------------- | -------------- |
| **Core SDK**           | `packages/core-sdk/`                                   | DEV02      | T1   | Platform Engineering | Planned        |
| **Runtime**            | `packages/runtime/`                                    | DEV03      | T1   | Platform Engineering | Planned        |
| **Memory**             | `packages/memory/`                                     | CA-03      | T1   | AI Architecture      | Planned        |
| **Knowledge**          | `packages/knowledge/`                                  | CA-02      | T1   | AI Architecture      | Planned        |
| **Intent**             | `packages/intent/`                                     | CA-01      | T1   | AI Architecture      | Planned        |
| **Workflow**           | `packages/workflow/`                                   | DEV26      | T1   | Platform Engineering | Planned        |
| **Planning**           | `packages/planning/`                                   | DEV21      | T1   | AI Architecture      | Planned        |
| **Task Execution**     | `packages/task-execution/`                             | DEV22      | T1   | Platform Engineering | Planned        |
| **Agent Coordination** | `packages/agent-coordination/`                         | DEV23      | T1   | AI Architecture      | Planned        |
| **Tool Invocation**    | `packages/tool-invocation/`                            | DEV24      | T1   | AI Architecture      | Planned        |
| **Session**            | `packages/session/`                                    | DEV27      | T1   | Platform Engineering | Planned        |
| **Conversation**       | `packages/conversation/`                               | DEV28      | T1   | AI Architecture      | Planned        |
| **Human Interaction**  | `packages/human-interaction/`                          | DEV29      | T1   | AI Architecture      | Planned        |
| **Rhino**              | `packages/rhino/` · `apps/rhino-plugin/`               | DEV04–07   | T3   | Product Engineering  | Planned        |
| **Grasshopper**        | `packages/grasshopper/` · `apps/grasshopper-platform/` | DEV08–19   | T3   | Product Engineering  | Planned        |
| **Revit**              | `packages/revit/` · `apps/revit-plugin/`               | Future DEV | T3   | Product Engineering  | Reserved       |
| **Dynamo**             | `packages/dynamo/` · `apps/dynamo-platform/`           | Future DEV | T3   | Product Engineering  | Reserved       |
| **Blender**            | `packages/blender/` · `apps/blender-addon/`            | Future DEV | T3   | Product Engineering  | Reserved       |
| **Future Platforms**   | `packages/<platform>/`                                 | DEV30R12   | T4   | Product Engineering  | On declaration |

**Transitional implementation:** Project Brain em `src/atlas/project_brain/` → target `packages/core/project-brain/` — DEV01 §4.4.

---

## 4. Package Profiles — Cognitive Core

### 4.1 Core SDK

| Attribute            | Definition                                                                                                                                                                |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Cognitive nucleus — all intelligence services, DTOs, public facades — no platform I/O                                                                                     |
| **Owner**            | Platform Engineering · Chief AI Architect                                                                                                                                 |
| **Dependencies**     | T0: `shared`, `interfaces`, `events` · CA-01 (conceptual)                                                                                                                 |
| **Public APIs**      | Core SDK API · Intent API · Planning API · Agent API · Tool API · Conversation API · Human Interaction API — [DEV02 §15](../../docs/development/CORE_SDK_ARCHITECTURE.md) |
| **Internal APIs**    | Service implementations · LLM adapters · internal graph builders                                                                                                          |
| **Lifecycle**        | Proposal (ADR) → Register → Develop → Review → Release (SemVer) → Deprecate (ADR)                                                                                         |
| **Build Strategy**   | Independent `pyproject.toml` · wheel per sub-module · C# bindings via `sdk/csharp/`                                                                                       |
| **Testing Strategy** | `tests/core-sdk/` — unit · contract · integration per sub-module                                                                                                          |
| **Compatibility**    | Frozen — AR01 · [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md) #1                                                                            |

**Sub-modules:** `intent-orchestration/` (DEV20) · `planning/` (DEV21) · `agent-coordination/` (DEV23) · `tool-invocation/` (DEV24) · `multi-agent-collaboration/` (DEV25) · `conversation/` (DEV28) · `human-interaction/` (DEV29)

---

### 4.2 Runtime

| Attribute            | Definition                                                                                                                      |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Execution host — process lifecycle, plugin manager, DI, command router, event bus, health                                       |
| **Owner**            | Platform Engineering                                                                                                            |
| **Dependencies**     | Core SDK (public) · T0 kernel · DEV03 boundary                                                                                  |
| **Public APIs**      | Runtime API · Plugin API · Health API · Telemetry API · Audit API — [DEV03 §15](../../docs/development/RUNTIME_ARCHITECTURE.md) |
| **Internal APIs**    | Plugin loader · recovery manager · internal session host                                                                        |
| **Lifecycle**        | Same as §4.1                                                                                                                    |
| **Build Strategy**   | Python package + optional host executable · plugin manifest schema                                                              |
| **Testing Strategy** | `tests/runtime/` — lifecycle · plugin · DI · health                                                                             |
| **Compatibility**    | Frozen — AR01 · PCR #2                                                                                                          |

**Sub-modules:** `session/` (DEV27) · `task-execution/` (DEV22) · `gateway/` (AI Platform)

---

### 4.3 Memory

| Attribute            | Definition                                                                                                       |
| -------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Memory Manager — episodic, semantic, working memory — persistence and retrieval                                  |
| **Owner**            | AI Architecture                                                                                                  |
| **Dependencies**     | T0 · Knowledge (read via interface) · CA-03                                                                      |
| **Public APIs**      | Memory API · Store API · Retrieve API · Forget API — [CA-03 §15](../../docs/architecture/MEMORY_ARCHITECTURE.md) |
| **Internal APIs**    | Vector store adapters · embedding pipeline · consolidation engine                                                |
| **Lifecycle**        | Same as §4.1                                                                                                     |
| **Build Strategy**   | Python package · optional pgvector adapter                                                                       |
| **Testing Strategy** | `tests/core-sdk/memory/` or `tests/memory/` — unit · persistence · retrieval                                     |
| **Compatibility**    | Frozen — AR01 · PCR Memory contract                                                                              |

---

### 4.4 Knowledge

| Attribute            | Definition                                                                                                                  |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Knowledge Manager — USG operations, ontologies, semantic queries                                                            |
| **Owner**            | AI Architecture                                                                                                             |
| **Dependencies**     | T0 · Memory (interface) · CA-02                                                                                             |
| **Public APIs**      | Knowledge API · Graph API · Query API · Ontology API — [CA-02 §15](../../docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) |
| **Internal APIs**    | Graph store · inference engine · ingestion pipelines                                                                        |
| **Lifecycle**        | Same as §4.1                                                                                                                |
| **Build Strategy**   | Python package · graph backend pluggable                                                                                    |
| **Testing Strategy** | `tests/knowledge/` — graph ops · query · ontology                                                                           |
| **Compatibility**    | Frozen — AR01 · PCR Knowledge contract                                                                                      |

---

### 4.5 Workflow

| Attribute            | Definition                                                                                                 |
| -------------------- | ---------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Workflow Manager — process orchestration, checkpoints, state machines                                      |
| **Owner**            | Platform Engineering                                                                                       |
| **Dependencies**     | Core SDK · Runtime · Planning (interface) · DEV26                                                          |
| **Public APIs**      | Workflow API · Process API · Checkpoint API — [DEV26 §15](../../docs/development/WORKFLOW_ARCHITECTURE.md) |
| **Internal APIs**    | Workflow engine · registry · persistence adapters                                                          |
| **Lifecycle**        | Same as §4.1                                                                                               |
| **Build Strategy**   | Independent Python package                                                                                 |
| **Testing Strategy** | `tests/workflow/` — orchestration · checkpoint · recovery                                                  |
| **Compatibility**    | Frozen — AR01 · PCR Workflow contract                                                                      |

---

## 5. Package Profiles — Orchestration Layer

### 5.1 Planning

| Attribute            | Definition                                                                                                                                              |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Published Workflow → Plan — task decomposition, dependency ordering — [IMP07](../../docs/implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | AI Architecture · Planning Lead                                                                                                                         |
| **Dependencies**     | Core SDK · Workflow (IMP06) · DEV21                                                                                                                     |
| **Public APIs**      | Planning API · Plan API · Graph API — [DEV21 §15](../../docs/development/PLANNING_ARCHITECTURE.md)                                                      |
| **Internal APIs**    | Plan Builder · Dependency Graph Manager · Optimizer                                                                                                     |
| **Lifecycle**        | Same as §4.1                                                                                                                                            |
| **Build Strategy**   | `packages/planning/` — IMP07                                                                                                                            |
| **Testing Strategy** | `tests/planning/` · `tests/contract/planning/`                                                                                                          |
| **Compatibility**    | Frozen — AR01 · PCR Planning contract                                                                                                                   |

---

### 5.2 Task Execution

| Attribute            | Definition                                                                                                                                             |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Responsibility**   | Published Plan → task execution — schedule · queue · recover — [IMP08](../../docs/implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | Platform Engineering · Task Execution Lead                                                                                                             |
| **Dependencies**     | Runtime (IMP02) · Planning (IMP07) · Agent Coordination · DEV22                                                                                        |
| **Public APIs**      | Task Execution API · Run API · Status API — [DEV22 §15](../../docs/development/TASK_EXECUTION_ARCHITECTURE.md)                                         |
| **Internal APIs**    | Scheduler · queue · checkpoint · retry · rollback                                                                                                      |
| **Lifecycle**        | Same as §4.1                                                                                                                                           |
| **Build Strategy**   | `packages/task-execution/` — IMP08                                                                                                                     |
| **Testing Strategy** | `tests/task-execution/` · `tests/contract/task-execution/`                                                                                             |
| **Compatibility**    | Frozen — AR01 · PCR Task Execution contract                                                                                                            |

---

### 5.3 Agent Coordination

| Attribute            | Definition                                                                                                                                         |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Task → agent assignment — capability · sync · health — [IMP09](../../docs/implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | AI Architecture · Agent Coordination Lead                                                                                                          |
| **Dependencies**     | Runtime (IMP02) · Task Execution (IMP08) · DEV23                                                                                                   |
| **Public APIs**      | Agent Coordination API · Assign API · Capability API — [DEV23 §15](../../docs/development/AGENT_COORDINATION_ARCHITECTURE.md)                      |
| **Internal APIs**    | Agent Registry · Task Dispatcher · State Synchronizer · Health Manager                                                                             |
| **Lifecycle**        | Same as §4.1                                                                                                                                       |
| **Build Strategy**   | `packages/agent-coordination/` — IMP09                                                                                                             |
| **Testing Strategy** | `tests/agent-coordination/` · `tests/contract/agent-coordination/`                                                                                 |
| **Compatibility**    | Frozen — AR01 · PCR Agent Coordination contract                                                                                                    |

---

### 5.4 Tool Invocation

| Attribute            | Definition                                                                                                                                         |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Capability → tool call — registry · sandbox · normalize — [IMP10](../../docs/implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | AI Architecture · Tool Invocation Lead                                                                                                             |
| **Dependencies**     | Runtime (IMP02) · Agent Coordination (IMP09) · DEV24                                                                                               |
| **Public APIs**      | Tool Invocation API · Invoke API · Schema API — [DEV24 §15](../../docs/development/TOOL_INVOCATION_ARCHITECTURE.md)                                |
| **Internal APIs**    | Tool registry · sandbox · MCP adapters                                                                                                             |
| **Lifecycle**        | Same as §4.1                                                                                                                                       |
| **Build Strategy**   | `packages/tool-invocation/` — IMP10                                                                                                                |
| **Testing Strategy** | `tests/tool-invocation/` · `tests/contract/tool-invocation/`                                                                                       |
| **Compatibility**    | Frozen — AR01 · PCR Tool Invocation contract                                                                                                       |

---

### 5.5 Session

| Attribute            | Definition                                                                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| **Responsibility**   | Operational continuity — lifecycle · context · recovery — [IMP11](../../docs/implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | Platform Engineering · Session Lead                                                                                                        |
| **Dependencies**     | Runtime (IMP02) · DEV27                                                                                                                    |
| **Public APIs**      | Session API · Create API · Context API · Close API — [DEV27 §15](../../docs/development/SESSION_ARCHITECTURE.md)                           |
| **Internal APIs**    | Session store · TTL manager · binding resolver                                                                                             |
| **Lifecycle**        | Same as §4.1                                                                                                                               |
| **Build Strategy**   | `packages/session/` — IMP11                                                                                                                |
| **Testing Strategy** | `tests/session/` · `tests/contract/session/`                                                                                               |
| **Compatibility**    | Frozen — AR01 · PCR Session contract                                                                                                       |

---

### 5.6 Conversation

| Attribute            | Definition                                                                                                                              |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Dialogue structure — messages · turns · history — [IMP12](../../docs/implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | AI Architecture · Conversation Lead                                                                                                     |
| **Dependencies**     | Runtime (IMP02) · Session (IMP11) · DEV28                                                                                               |
| **Public APIs**      | Conversation API · Message API · Timeline API — [DEV28 §15](../../docs/development/CONVERSATION_ARCHITECTURE.md)                        |
| **Internal APIs**    | Message store · thread manager · summarizer                                                                                             |
| **Lifecycle**        | Same as §4.1                                                                                                                            |
| **Build Strategy**   | `packages/conversation/` — IMP12                                                                                                        |
| **Testing Strategy** | `tests/conversation/` · `tests/contract/conversation/`                                                                                  |
| **Compatibility**    | Frozen — AR01 · PCR Conversation contract                                                                                               |

---

### 5.7 Human Interaction

| Attribute            | Definition                                                                                                                                         |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Human I/O — channels · input · output · accessibility — [IMP13](../../docs/implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) |
| **Owner**            | AI Architecture · Human Interaction Lead · Product Engineering                                                                                     |
| **Dependencies**     | Runtime (IMP02) · Conversation (IMP12) · DEV29                                                                                                     |
| **Public APIs**      | Human Interaction API · Input API · Output API · Channel API — [DEV29 §15](../../docs/development/HUMAN_INTERACTION_ARCHITECTURE.md)               |
| **Internal APIs**    | Channel adapters · modality router · feedback collector                                                                                            |
| **Lifecycle**        | Same as §4.1                                                                                                                                       |
| **Build Strategy**   | `packages/human-interaction/` — IMP13                                                                                                              |
| **Testing Strategy** | `tests/human-interaction/` · `tests/contract/human-interaction/`                                                                                   |
| **Compatibility**    | Frozen — AR01 · PCR Human Interaction contract                                                                                                     |

---

## 6. Package Profiles — Native Platforms

### 6.1 Rhino

| Attribute            | Definition                                                                              |
| -------------------- | --------------------------------------------------------------------------------------- |
| **Responsibility**   | Rhino domain intelligence + native plugin host — observer, command engine, context sync |
| **Owner**            | Product Engineering                                                                     |
| **Dependencies**     | Core SDK (via Runtime) · Geometry · DEV04–07                                            |
| **Public APIs**      | Rhino Platform API · Observer API · Command API · Context API — DEV04–07 §15            |
| **Internal APIs**    | RhinoCommon adapters · document hooks · transaction manager                             |
| **Lifecycle**        | Platform ADR → Register → Plugin + package pair → Certify → Release                     |
| **Build Strategy**   | C# `apps/rhino-plugin/` + Python `packages/rhino/` · `.rhp` artifact                    |
| **Testing Strategy** | `tests/rhino/` — observers · command-engine · context-sync · plugin smoke               |
| **Compatibility**    | Frozen — AR01 · PCR Rhino Platform contract                                             |

**Apps path:** `apps/rhino-plugin/` — **thin** — no cognitive logic — DEV04R1.

---

### 6.2 Grasshopper

| Attribute            | Definition                                                                           |
| -------------------- | ------------------------------------------------------------------------------------ |
| **Responsibility**   | Parametric domain — GDM, PSG, PCM, lifecycle, execution, generation, analysis, debug |
| **Owner**            | Product Engineering                                                                  |
| **Dependencies**     | Core SDK · Rhino (optional bridge) · DEV08–19                                        |
| **Public APIs**      | GH Platform API · GDM API · PSG API · Command API · Generation API — DEV08–19 §15    |
| **Internal APIs**    | Graph resolver · component registry · solver adapters                                |
| **Lifecycle**        | Same as §6.1                                                                         |
| **Build Strategy**   | C# `apps/grasshopper-platform/` + Python `packages/grasshopper/`                     |
| **Testing Strategy** | `tests/grasshopper/` — definition · psg · pcm · lifecycle · execution · generation   |
| **Compatibility**    | Frozen — AR01 · PCR Grasshopper Platform contract                                    |

---

### 6.3 Revit

| Attribute            | Definition                                                                     |
| -------------------- | ------------------------------------------------------------------------------ |
| **Responsibility**   | BIM platform integration — Revit API adapter, model sync, family intelligence  |
| **Owner**            | Product Engineering                                                            |
| **Dependencies**     | Core SDK (via Runtime) · Knowledge · Future DEV document                       |
| **Public APIs**      | Revit Platform API (planned) · Model Sync API · Element API                    |
| **Internal APIs**    | Revit API wrapper · BIM schema mapper · transaction manager                    |
| **Lifecycle**        | DEV-31+ document → Compatibility Declaration → ADR → Register → Develop        |
| **Build Strategy**   | C# `apps/revit-plugin/` + Python `packages/revit/`                             |
| **Testing Strategy** | `tests/revit/` (planned) — mock Revit API · integration smoke                  |
| **Compatibility**    | **Future** — requires DEV30R12 Compatibility Declaration before implementation |

**Status:** **Reserved** — no implementation until formal DEV document + AR01 amendment path.

---

### 6.4 Dynamo

| Attribute            | Definition                                                                 |
| -------------------- | -------------------------------------------------------------------------- |
| **Responsibility**   | Visual programming platform — graph model, node library, execution bridge  |
| **Owner**            | Product Engineering                                                        |
| **Dependencies**     | Core SDK · Revit (optional) · Grasshopper (conceptual parity) · Future DEV |
| **Public APIs**      | Dynamo Platform API (planned) · Graph API · Node API                       |
| **Internal APIs**    | Dynamo runtime bridge · node registry · execution scheduler                |
| **Lifecycle**        | Same as §6.3                                                               |
| **Build Strategy**   | C# `apps/dynamo-platform/` + Python `packages/dynamo/`                     |
| **Testing Strategy** | `tests/dynamo/` (planned)                                                  |
| **Compatibility**    | **Future** — DEV30R12                                                      |

**Status:** **Reserved**.

---

### 6.5 Blender

| Attribute            | Definition                                                            |
| -------------------- | --------------------------------------------------------------------- |
| **Responsibility**   | 3D content platform — mesh intelligence, ArchViz pipeline, addon host |
| **Owner**            | Product Engineering                                                   |
| **Dependencies**     | Core SDK · Geometry · ArchViz engines · Future DEV                    |
| **Public APIs**      | Blender Platform API (planned) · Mesh API · Scene API                 |
| **Internal APIs**    | Blender Python API wrapper · mesh operators · render pipeline         |
| **Lifecycle**        | Same as §6.3                                                          |
| **Build Strategy**   | Python `apps/blender-addon/` + `packages/blender/`                    |
| **Testing Strategy** | `tests/blender/` (planned) — headless Blender CI                      |
| **Compatibility**    | **Future** — DEV30R12                                                 |

**Status:** **Reserved**.

---

### 6.6 Future Platforms

| Attribute            | Definition                                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------------- |
| **Responsibility**   | Extensibility slot for third native platforms (SketchUp, ArchiCAD, Unity, …)                      |
| **Owner**            | Product Engineering · Chief Product Architect                                                     |
| **Dependencies**     | Core SDK (mandatory) · T0 kernel · declared in Compatibility Report                               |
| **Public APIs**      | Platform-specific — defined in new DEV document                                                   |
| **Internal APIs**    | Native API adapters — isolated per platform                                                       |
| **Lifecycle**        | **Compatibility Declaration** (DEV30R12) → DEV document → ADR → ENG03 registry update → Implement |
| **Build Strategy**   | Per platform — `packages/<platform>/` + `apps/<platform>-*/`                                      |
| **Testing Strategy** | `tests/<platform>/` — mandatory before Stable                                                     |
| **Compatibility**    | Must declare compatibility with AR01 · must not break frozen contracts                            |

**Rule ENG03R9:** No Future Platform package without DEV30R12 declaration.

---

## 7. Supporting Kernel Packages

| Package                | Path                           | Responsibility                               | Owner                |
| ---------------------- | ------------------------------ | -------------------------------------------- | -------------------- |
| **shared**             | `packages/shared/`             | Domain primitives — errors, IDs, entity base | Platform Engineering |
| **interfaces**         | `packages/interfaces/`         | Cross-package ports · DTOs                   | Platform Engineering |
| **events**             | `packages/events/`             | Event envelope · outbox schema               | Platform Engineering |
| **geometry**           | `packages/geometry/`           | Platform-agnostic geometry primitives        | Platform Engineering |
| **core/project-brain** | `packages/core/project-brain/` | Project Brain bounded context (transitional) | Product Engineering  |

_Full cognitive domain packages (materials, simulation, …) — [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) DEV01 §5._

---

## 8. Standard Lifecycle

| Phase               | Gate                           | Artifact                                 |
| ------------------- | ------------------------------ | ---------------------------------------- |
| **1. Proposal**     | ADR or EDR                     | Package justification · DEV traceability |
| **2. Registration** | ENG03 registry update          | Owner · path · tier assigned             |
| **3. Scaffold**     | Repository validator pass      | `pyproject.toml` · README · tests dir    |
| **4. Development**  | ENG01R6 · ENG01R7              | Tests · review · docs                    |
| **5. Integration**  | import-linter · contract check | Dependency Registry updated              |
| **6. Release**      | SemVer tag · ENG01R8           | Release Manifest entry                   |
| **7. Deprecation**  | ADR · Evolution Registry       | Migration guide · sunset date            |

---

## 9. Standard Build Strategy

| Stack              | Build tool                      | Output          | CI gate                |
| ------------------ | ------------------------------- | --------------- | ---------------------- |
| **Python package** | `uv` / `pip` · `pyproject.toml` | wheel · sdist   | `make test` · coverage |
| **C# plugin**      | `dotnet build`                  | `.rhp` · `.gha` | plugin smoke test      |
| **Composite**      | Makefile target per package     | Multi-artifact  | Full `make ci`         |

**Rule:** Every package **must** build independently — ENG03R10.

---

## 10. Standard Testing Strategy

| Level            | Location                                | Scope                    |
| ---------------- | --------------------------------------- | ------------------------ |
| **Unit**         | `tests/<domain>/unit/` or package-local | Module logic             |
| **Contract**     | `tests/<domain>/contract/`              | Public API stability     |
| **Integration**  | `tests/integration/<domain>/`           | Cross-package            |
| **Architecture** | `tests/governance/`                     | import-linter · registry |

Per [Testing Strategy](../testing/TESTING_STRATEGY.md) · ENG01R6 · ENG03R6.

---

## 11. Dependency Matrix (summary)

```
T0 (shared, interfaces, events)
    ↓
T1 (core-sdk, runtime, memory, knowledge, workflow)
    ↓
T2 (planning, task-execution, agent-coord, tool-invocation, session, conversation, human-interaction)
    ↓
T3 (rhino, grasshopper, revit, dynamo, blender)
    ↓
T5 (apps/* — consume T1–T3 via SDK only)
```

**Forbidden:** T3 → T2 internal imports · Apps → T1 internal · Any cycle — ENG03R5.

Full matrix: [Dependency Matrix](../../releases/v1.0/DEPENDENCY_MATRIX.md).

---

## 12. Rules

| Rule         | Statement                                                           |
| ------------ | ------------------------------------------------------------------- |
| **ENG03R1**  | Todo package deve estar registado nesta Package Architecture.       |
| **ENG03R2**  | Todo package possui exactamente uma autoridade DEV ou CA primária.  |
| **ENG03R3**  | Integração cross-package ocorre exclusivamente via APIs públicas.   |
| **ENG03R4**  | Todo package possui owner registado — ENG01R5 · ENG13R2.            |
| **ENG03R5**  | Toda dependência deve ser explícita e acíclica.                     |
| **ENG03R6**  | Todo package possui suite de testes conforme Testing Strategy.      |
| **ENG03R7**  | Alteração breaking em API pública exige ADR + major SemVer.         |
| **ENG03R8**  | Apps nativos (T5) não contêm lógica cognitiva — DEV01R3 · DEV04R1.  |
| **ENG03R9**  | Future Platforms exigem Compatibility Declaration — DEV30R12.       |
| **ENG03R10** | Todo package deve buildar independentemente.                        |
| **ENG03R11** | APIs internas não podem ser importadas across package boundaries.   |
| **ENG03R12** | Package Architecture permanece compatível com AR01 · ENG01 · ENG13. |

**Status:** Frozen — changes require EDR + ENG03 amendment.

---

## 13. Compatibility Declaration

| Scope     | Reference                | Relationship                      |
| --------- | ------------------------ | --------------------------------- |
| **AR01**  | Architecture Release 1.0 | All Release 1.0 packages frozen   |
| **ENG01** | Engineering Governance   | Quality · release · test policies |
| **ENG13** | Repository Architecture  | Physical paths                    |
| **DEV01** | Monorepo Architecture    | Cognitive mapping — complementary |
| **DEV30** | Architecture Baseline    | DEV30R12 for new platforms        |

**Não altera contratos públicos.** **Não modifica Architecture Baseline.** Define exclusivamente packages de engenharia.

---

## 14. Integration

| Document                                                                                                                            | Integration                            |
| ----------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                                       | Parent — ENG01 §12 Package Policy      |
| [Repository Architecture](REPOSITORY_ARCHITECTURE.md)                                                                               | Physical paths — ENG13                 |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)                                                                    | Cognitive detail — DEV01 §5            |
| [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md)                                                         | Public API contracts                   |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                                  | Test taxonomy                          |
| [Build & Workspace Architecture](BUILD_WORKSPACE_ARCHITECTURE.md)                                                                   | Build · workspace · Turbo — ENG04      |
| [Dependency Architecture](DEPENDENCY_ARCHITECTURE.md)                                                                               | Import rules · validation — ENG05      |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)                                                                 | Package quality gates — ENG06          |
| [Testing Architecture](TESTING_ARCHITECTURE.md)                                                                                     | Per-package test requirements — ENG07  |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)                                                             | Per-package SemVer — ENG08             |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                                                                                   | Plugin security · sandbox — ENG09      |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                                                                         | Plugin telemetry — ENG10               |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                                     | Per-package perf budgets — ENG11       |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                                           | Package scaffolds · generators — ENG12 |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | Package map authority — IMP01          |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | Runtime package map — IMP02            |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | `packages/memory/` — IMP03             |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | `packages/knowledge/` — IMP04          |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | `packages/intent/` — IMP05             |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | `packages/workflow/` — IMP06           |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | `packages/planning/` — IMP07           |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | `packages/task-execution/` — IMP08     |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | `packages/agent-coordination/` — IMP09 |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | `packages/tool-invocation/` — IMP10    |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | `packages/session/` — IMP11            |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | `packages/conversation/` — IMP12       |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | `packages/human-interaction/` — IMP13  |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                 | #100                                   |

### Ownership matrix

| Topic                                     | Owner                |
| ----------------------------------------- | -------------------- |
| **Package Architecture**                  | **ENG03 (this doc)** |
| **Package Registry maintenance**          | Platform Engineering |
| **Platform packages (Rhino, GH, …)**      | Product Engineering  |
| **Cognitive packages (Core SDK modules)** | AI Architecture      |
| **Contract validation**                   | Compliance Manager   |

---

## 15. Epilogue

Packages são a **unidade atómica de responsabilidade** do PE AI Studio.

Com ENG03, cada módulo cognitivo, cada plataforma nativa e cada extensão futura possui **registo oficial** — owner, contrato, dependências, lifecycle e testes — rastreável até a [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md).

> _"A Package Architecture estabelece o registo oficial de todos os packages do PE AI Studio, garantindo responsabilidade única, contratos explícitos, dependências acíclicas e rastreabilidade até a Architecture Release 1.0."_

---

## Document History

| Version | Date       | Author                   | Changes                                                                           |
| ------- | ---------- | ------------------------ | --------------------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Package Architecture — ENG03-PEAI-2026 — 18 platform packages inventoried |

**Retention:** Permanent — package registry record.  
**Distribution:** All engineering; Platform · Product Engineering; audit on request.
