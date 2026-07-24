# Architecture Inventory — Release 1.0

## Inventário Completo da Arquitetura PE AI Studio

| Field                 | Value                                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------------------ |
| **Document ID**       | AR01-INV-2026                                                                                          |
| **Release**           | Architecture Release 1.0                                                                               |
| **Baseline**          | [Architecture Baseline & Governance](../../docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md) DEV30 |
| **Release authority** | [Architecture Release 1.0](ARCHITECTURE_RELEASE.md) AR01-PEAI-2026                                     |
| **Version**           | 1.0                                                                                                    |
| **Status**            | **Official — Release 1.0 Inventory**                                                                   |
| **Generated**         | 2026-07-23                                                                                             |
| **Scope**             | CA-01→06 · DEV-01→30 · Governance · Release                                                            |

---

## 1. Executive Summary

Este inventário cataloga **absolutamente toda a arquitetura normativa** congelada no [Architecture Release 1.0](ARCHITECTURE_RELEASE.md) — documentos, packages, graph schemas, pipelines, componentes, modelos, APIs, regras, testes e integrações.

---

## 2. Statistics — Release 1.0

| Category                            | Count     | Status                                        |
| ----------------------------------- | --------- | --------------------------------------------- |
| **Normative documents**             | **36**    | CA-01→06 · DEV-01→30                          |
| **Release documents**               | **5**     | AR01 · Inventory · Matrix · PCR · Conformance |
| **Governance documents**            | **8+**    | GOVERNANCE · ED-001 · Manifest · Manual · …   |
| **Packages (planned monorepo)**     | **33**    | MONOREPO §5.1                                 |
| **Core SDK modules**                | **7**     | DEV02 cognitive nucleus                       |
| **Apps (planned)**                  | **6**     | Rhino · GH · CLI · Desktop · Web · Cloud      |
| **Graph schemas**                   | **36**    | 30 DEV + 6 CA baseline                        |
| **Official components**             | **~312**  | ~10.4 avg × 30 DEV docs                       |
| **Canonical models**                | **~248**  | ~8.3 avg × 30 DEV docs                        |
| **Official pipelines**              | **~248**  | ~8.3 avg × 30 DEV docs                        |
| **Public APIs**                     | **~186**  | Documented per DEV §15.2                      |
| **Frozen rules (R\*)**              | **360**   | 12 rules × 30 DEV documents                   |
| **Principles (P\*)**                | **~300**  | 10 principles × 30 DEV documents              |
| **Planned test suites**             | **32**    | Per DEV §12 + MONOREPO §12                    |
| **Implemented test dirs (current)** | **4**     | unit · integration · atlas · shared           |
| **Official contracts**              | **18**    | DEV30 §8                                      |
| **Integration edges**               | **~420+** | Cross-links across ecosystem                  |
| **Governance coverage**             | **100%**  | All normative docs in GOVERNANCE + ED-001     |
| **Versioning coverage**             | **100%**  | All docs have Document ID + version           |
| **Cross-link coverage**             | **100%**  | Upstream/downstream per DEV §19               |
| **Auditability**                    | **100%**  | DEV30 §12 checklist applicable                |

---

## 3. Domain Index

| Domain                                                             | Documents | Graph                             | Package ref                                      |
| ------------------------------------------------------------------ | --------- | --------------------------------- | ------------------------------------------------ |
| [CA — Cognitive Architecture](#4-ca--cognitive-architecture)       | 6         | COG · USG · MEM · REA · ACO · OPG | memory · knowledge · reasoning · agents          |
| [DEV — Development Architecture](#5-dev--development-architecture) | 30        | 30 graphs                         | monorepo full                                    |
| [Governance](#6-governança)                                        | 8+        | BLG                               | tools/architecture-baseline                      |
| [Runtime](#7-runtime-dev03)                                        | 1         | RTG                               | packages/runtime                                 |
| [Core SDK](#8-core-sdk-dev02)                                      | 1         | SDK                               | packages/core-sdk                                |
| [Rhino](#9-rhino-dev04dev07)                                       | 4         | RPG · ROG · RCG · RCSG            | apps/rhino-plugin · packages/rhino               |
| [Grasshopper](#10-grasshopper-dev08dev19)                          | 12        | 12 graphs                         | apps/grasshopper-platform · packages/grasshopper |
| [Workflow](#11-workflow-dev26)                                     | 1         | WFG                               | packages/workflow                                |
| [Session](#12-session-dev27)                                       | 1         | SES                               | packages/runtime/session                         |
| [Conversation](#13-conversation-dev28)                             | 1         | CNV                               | packages/core-sdk/conversation                   |
| [Human Interaction](#14-human-interaction-dev29)                   | 1         | HIX                               | packages/core-sdk/human-interaction              |

---

## 4. CA — Cognitive Architecture

### 4.1 Normative documents (CA-01 → CA-06)

| ID    | Document                                                                                                    | Document ID    | Graph schema                      |
| ----- | ----------------------------------------------------------------------------------------------------------- | -------------- | --------------------------------- |
| CA-01 | [Cognitive Architecture](../../docs/architecture/COGNITIVE_ARCHITECTURE.md)                                 | CA-PEAI-2026   | `COG_*` Cognitive Graph           |
| CA-02 | [Knowledge Graph Architecture](../../docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | KGA-PEAI-2026  | `USG` Unified Semantic Graph      |
| CA-03 | [Memory Architecture](../../docs/architecture/MEMORY_ARCHITECTURE.md)                                       | MA-PEAI-2026   | `MEM_*` Memory Graph              |
| CA-04 | [Reasoning Architecture](../../docs/architecture/REASONING_ARCHITECTURE.md)                                 | RA-PEAI-2026   | `REA_*` Reasoning Graph           |
| CA-05 | [Multi-Agent Orchestration Architecture](../../docs/architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | MAOA-PEAI-2026 | `ACO_*` Agent Collaboration Graph |
| CA-06 | [PE AI Studio Operating System](../../docs/architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | PAOS-PEAI-2026 | `OPG_*` Operating Graph           |

### 4.2 Supporting layer documents (not in baseline count)

| Document                                                                                                                  | Purpose                                               |
| ------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| [API Architecture](../../docs/architecture/API_ARCHITECTURE.md)                                                           | API layer reference                                   |
| [Application Architecture](../../docs/architecture/APPLICATION_ARCHITECTURE.md)                                           | Application layer                                     |
| [Domain Architecture](../../docs/architecture/DOMAIN_ARCHITECTURE.md)                                                     | Domain layer                                          |
| [Infrastructure Architecture](../../docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md)                                     | Infrastructure layer                                  |
| [Briefing Intelligence Architecture](../../docs/architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                       | Briefing comprehension · inference · strategy — DOC01 |
| [Autonomous Execution Architecture](../../docs/architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                         | Digital architect execution · states · audit — AUT01  |
| [Rhino Autonomous Agent Architecture](../../docs/architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                     | AUT-RH · modeling · validation · recovery — AUT02     |
| [Grasshopper Autonomous Agent Architecture](../../docs/architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)         | AUT-GH · graph · execution · repair — AUT03           |
| [Rhino Execution Engine Architecture](../../docs/architecture/RHINO_EXECUTION_ENGINE_ARCHITECTURE.md)                     | Rhino execution — AUT04                               |
| [Grasshopper Execution Engine Architecture](../../docs/architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md)         | Grasshopper execution — AUT05                         |
| [Revit Execution Engine Architecture](../../docs/architecture/REVIT_EXECUTION_ENGINE_ARCHITECTURE.md)                     | Revit execution — AUT06                               |
| [QGIS Execution Engine Architecture](../../docs/architecture/QGIS_EXECUTION_ENGINE_ARCHITECTURE.md)                       | QGIS execution — AUT07                                |
| [AutoCAD Execution Engine Architecture](../../docs/architecture/AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md)                 | AutoCAD execution — AUT08                             |
| [3ds Max Execution Engine Architecture](../../docs/architecture/THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md)             | 3ds Max execution — AUT09                             |
| [Render Pipeline Engine Architecture](../../docs/architecture/RENDER_PIPELINE_ENGINE_ARCHITECTURE.md)                     | Render pipeline — AUT10                               |
| [Document Generation Engine Architecture](../../docs/architecture/DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md)             | Document generation — AUT11                           |
| [BIM Coordination Engine Architecture](../../docs/architecture/BIM_COORDINATION_ENGINE_ARCHITECTURE.md)                   | BIM coordination — AUT12                              |
| [Validation Execution Engine Architecture](../../docs/architecture/VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md)           | Validation execution — AUT13                          |
| [OpenAI Cognitive Runtime Architecture](../../docs/architecture/OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                 | OpenAI Responses API · OCR runtime — AUT14            |
| [Software Orchestrator Architecture](../../docs/architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                       | Multi-software SOR · pipelines — AUT15                |
| [Decision Intelligence Architecture](../../docs/architecture/DECISION_INTELLIGENCE_ARCHITECTURE.md)                       | Decision intelligence · MCDA · trace — DEC01          |
| [Architectural Decision Engine Architecture](../../docs/architecture/ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)       | Architectural decision · ADE_* — DEC02                |
| [Multi-Criteria Evaluation Engine Architecture](../../docs/architecture/MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) | MCE · ranking — DEC03                                 |
| [Architectural Constraint Engine Architecture](../../docs/architecture/ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)   | Constraint graph · CON_* — DEC04                      |
| [Optimization Engine Architecture](../../docs/architecture/OPTIMIZATION_ENGINE_ARCHITECTURE.md)                           | Optimization · OPT_* — DEC05                          |
| [Explainability Engine Architecture](../../docs/architecture/EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                       | Explainability · XPL_* — DEC06                        |
| [Capability Routing Architecture](../../docs/architecture/CAPABILITY_ROUTING_ARCHITECTURE.md)                             | Capability routing · CRT_* — DEC07                    |
| [Architectural Intent Language Architecture](../../docs/architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)       | AIL · platform-neutral intent — DEC08                 |
| [PE AI Core Runtime Architecture](../../docs/architecture/PE_AI_CORE_RUNTIME_ARCHITECTURE.md)                             | Core kernel · KRN_* — KRN01                           |
| [Agent Orchestrator Kernel Architecture](../../docs/architecture/AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md)               | Agent orchestrator — KRN02                            |
| [Workflow Kernel Architecture](../../docs/architecture/WORKFLOW_KERNEL_ARCHITECTURE.md)                                   | Workflow kernel — KRN03                               |
| [Execution Graph Kernel Architecture](../../docs/architecture/EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md)                     | Execution graph — KRN04                               |
| [State Machine Kernel Architecture](../../docs/architecture/STATE_MACHINE_KERNEL_ARCHITECTURE.md)                         | State machine — KRN05                                 |
| [Task Scheduler Kernel Architecture](../../docs/architecture/TASK_SCHEDULER_KERNEL_ARCHITECTURE.md)                       | Task scheduler — KRN06                                |
| [Dependency Resolver Kernel Architecture](../../docs/architecture/DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md)             | Dependency resolver — KRN07                           |
| [Context Kernel Architecture](../../docs/architecture/CONTEXT_KERNEL_ARCHITECTURE.md)                                     | Context kernel — KRN08                                |
| [Capability Registry Kernel Architecture](../../docs/architecture/CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md)             | Capability registry — KRN09                           |
| [Plugin Manager Kernel Architecture](../../docs/architecture/PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md)                       | Plugin manager — KRN10                                |
| [Project Memory Architecture](../../docs/architecture/PROJECT_MEMORY_ARCHITECTURE.md)                                     | Project memory · MEM_* — MEM01                        |
| [Knowledge Memory Engine Architecture](../../docs/architecture/KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)                   | Knowledge memory — MEM02                              |
| [Client Memory Engine Architecture](../../docs/architecture/CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)                         | Client memory — MEM03                                 |
| [Design History Engine Architecture](../../docs/architecture/DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)                       | Design history — MEM04                                |
| [Semantic Search Engine Architecture](../../docs/architecture/SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)                     | Semantic search — MEM05                               |
| [Version Graph Engine Architecture](../../docs/architecture/VERSION_GRAPH_ENGINE_ARCHITECTURE.md)                         | Version graph — MEM06                                 |
| [Embedding Engine Architecture](../../docs/architecture/EMBEDDING_ENGINE_ARCHITECTURE.md)                                 | Embedding — MEM07                                     |
| [Retrieval Engine Architecture](../../docs/architecture/RETRIEVAL_ENGINE_ARCHITECTURE.md)                                 | Retrieval — MEM08                                     |
| [Memory Optimization Engine Architecture](../../docs/architecture/MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md)             | Memory optimization — MEM09                           |
| [Long-Term Memory Architecture](../../docs/architecture/LONG_TERM_MEMORY_ARCHITECTURE.md)                                 | Long-term memory — MEM10                              |
| [Architecture Intelligence Architecture](../../docs/architecture/ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)               | Architecture knowledge · INT_* — INT01                |

### 4.3 CA packages (planned)

| Package                   | CA ref        | Manager             |
| ------------------------- | ------------- | ------------------- |
| `packages/memory/`        | CA-03         | Memory Manager      |
| `packages/knowledge/`     | CA-02         | Knowledge Manager   |
| `packages/reasoning/`     | CA-04         | Reasoning Manager   |
| `packages/agents/`        | CA-05         | Agent Manager       |
| `packages/orchestration/` | CA-05 · CA-06 | OIE · Workflow      |
| `packages/runtime/`       | CA-06         | Runtime Coordinator |
| `packages/planning/`      | CA-06         | Planning Manager    |
| `packages/context/`       | CA-06         | Context Manager     |

---

## 5. DEV — Development Architecture

### 5.1 Complete document registry (DEV-01 → DEV-30)

| ID     | Document                                                                                                     | Doc ID          | Graph    | Rules      | Tests                                       |
| ------ | ------------------------------------------------------------------------------------------------------------ | --------------- | -------- | ---------- | ------------------------------------------- |
| DEV-01 | [Monorepo Architecture](../../docs/development/MONOREPO_ARCHITECTURE.md)                                     | DEV01-PEAI-2026 | `DEV_*`  | DEV01R1–12 | `tests/` taxonomy                           |
| DEV-02 | [Core SDK Architecture](../../docs/development/CORE_SDK_ARCHITECTURE.md)                                     | DEV02-PEAI-2026 | `SDK_*`  | DEV02R1–12 | `tests/core-sdk/`                           |
| DEV-03 | [Runtime Architecture](../../docs/development/RUNTIME_ARCHITECTURE.md)                                       | DEV03-PEAI-2026 | `RTG_*`  | DEV03R1–12 | `tests/runtime/`                            |
| DEV-04 | [Rhino Plugin Architecture](../../docs/development/RHINO_PLUGIN_ARCHITECTURE.md)                             | DEV04-PEAI-2026 | `RPG_*`  | DEV04R1–12 | `tests/rhino/`                              |
| DEV-05 | [Rhino Observer Architecture](../../docs/development/RHINO_OBSERVER_ARCHITECTURE.md)                         | DEV05-PEAI-2026 | `ROG_*`  | DEV05R1–12 | `tests/rhino/observers/`                    |
| DEV-06 | [Rhino Command Engine Architecture](../../docs/development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)             | DEV06-PEAI-2026 | `RCG_*`  | DEV06R1–12 | `tests/rhino/command-engine/`               |
| DEV-07 | [Rhino Context Sync Architecture](../../docs/development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)      | DEV07-PEAI-2026 | `RCSG_*` | DEV07R1–12 | `tests/rhino/context-sync/`                 |
| DEV-08 | [Grasshopper Platform Architecture](../../docs/development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)             | DEV08-PEAI-2026 | `GPG_*`  | DEV08R1–12 | `tests/grasshopper/`                        |
| DEV-09 | [Grasshopper Definition Model](../../docs/development/GRASSHOPPER_DEFINITION_MODEL.md)                       | DEV09-PEAI-2026 | `GDM_*`  | DEV09R1–12 | `tests/grasshopper/definition/`             |
| DEV-10 | [Parametric Semantic Graph Architecture](../../docs/development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)   | DEV10-PEAI-2026 | `PSG_*`  | DEV10R1–12 | `tests/grasshopper/psg/`                    |
| DEV-11 | [Definition Lifecycle Architecture](../../docs/development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) | DEV11-PEAI-2026 | `GDL_*`  | DEV11R1–12 | `tests/grasshopper/lifecycle/`              |
| DEV-12 | [Execution Model Architecture](../../docs/development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)           | DEV12-PEAI-2026 | `GEX_*`  | DEV12R1–12 | `tests/grasshopper/execution/`              |
| DEV-13 | [Parametric Component Model Architecture](../../docs/development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) | DEV13-PEAI-2026 | `PCM_*`  | DEV13R1–12 | `tests/grasshopper/pcm/`                    |
| DEV-14 | [Grasshopper Observer Architecture](../../docs/development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)             | DEV14-PEAI-2026 | `GHO_*`  | DEV14R1–12 | `tests/grasshopper/observers/`              |
| DEV-15 | [GH Context Sync Architecture](../../docs/development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)   | DEV15-PEAI-2026 | `GCSG_*` | DEV15R1–12 | `tests/grasshopper/context-sync/`           |
| DEV-16 | [GH Command Engine Architecture](../../docs/development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)          | DEV16-PEAI-2026 | `GCE_*`  | DEV16R1–12 | `tests/grasshopper/command-engine/`         |
| DEV-17 | [GH Generation Engine Architecture](../../docs/development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)    | DEV17-PEAI-2026 | `GGE_*`  | DEV17R1–12 | `tests/grasshopper/generation/`             |
| DEV-18 | [GH Analysis Engine Architecture](../../docs/development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)        | DEV18-PEAI-2026 | `GAE_*`  | DEV18R1–12 | `tests/grasshopper/analysis/`               |
| DEV-19 | [GH Debug Engine Architecture](../../docs/development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)              | DEV19-PEAI-2026 | `GDE_*`  | DEV19R1–12 | `tests/grasshopper/debug/`                  |
| DEV-20 | [Intent Orchestration Architecture](../../docs/development/INTENT_ORCHESTRATION_ARCHITECTURE.md)             | DEV20-PEAI-2026 | `IOG_*`  | DEV20R1–12 | `tests/core-sdk/intent-orchestration/`      |
| DEV-21 | [Planning Architecture](../../docs/development/PLANNING_ARCHITECTURE.md)                                     | DEV21-PEAI-2026 | `PLG_*`  | DEV21R1–12 | `tests/core-sdk/planning/`                  |
| DEV-22 | [Task Execution Architecture](../../docs/development/TASK_EXECUTION_ARCHITECTURE.md)                         | DEV22-PEAI-2026 | `TEX_*`  | DEV22R1–12 | `tests/runtime/task-execution/`             |
| DEV-23 | [Agent Coordination Architecture](../../docs/development/AGENT_COORDINATION_ARCHITECTURE.md)                 | DEV23-PEAI-2026 | `ACG_*`  | DEV23R1–12 | `tests/core-sdk/agent-coordination/`        |
| DEV-24 | [Tool Invocation Architecture](../../docs/development/TOOL_INVOCATION_ARCHITECTURE.md)                       | DEV24-PEAI-2026 | `TIV_*`  | DEV24R1–12 | `tests/core-sdk/tool-invocation/`           |
| DEV-25 | [Multi-Agent Collaboration Architecture](../../docs/development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)   | DEV25-PEAI-2026 | `MAC_*`  | DEV25R1–12 | `tests/core-sdk/multi-agent-collaboration/` |
| DEV-26 | [Workflow Architecture](../../docs/development/WORKFLOW_ARCHITECTURE.md)                                     | DEV26-PEAI-2026 | `WFG_*`  | DEV26R1–12 | `tests/workflow/`                           |
| DEV-27 | [Session Architecture](../../docs/development/SESSION_ARCHITECTURE.md)                                       | DEV27-PEAI-2026 | `SES_*`  | DEV27R1–12 | `tests/runtime/session/`                    |
| DEV-28 | [Conversation Architecture](../../docs/development/CONVERSATION_ARCHITECTURE.md)                             | DEV28-PEAI-2026 | `CNV_*`  | DEV28R1–12 | `tests/core-sdk/conversation/`              |
| DEV-29 | [Human Interaction Architecture](../../docs/development/HUMAN_INTERACTION_ARCHITECTURE.md)                   | DEV29-PEAI-2026 | `HIX_*`  | DEV29R1–12 | `tests/core-sdk/human-interaction/`         |
| DEV-30 | [Architecture Baseline & Governance](../../docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md)             | DEV30-PEAI-2026 | `BLG_*`  | DEV30R1–12 | `tests/governance/architecture-baseline/`   |

---

## 6. Governança

### 6.1 Governance documents

| Document                                                                                         | Role                                    | Version     |
| ------------------------------------------------------------------------------------------------ | --------------------------------------- | ----------- |
| [Executive Directive 001](../../docs/directives/EXECUTIVE_DIRECTIVE_001.md)                      | Authorization — 122 Apêndice A entries  | Active      |
| [Governance](../../docs/GOVERNANCE.md)                                                           | Documentation hierarchy #1–68           | v2.66       |
| [Architecture Baseline & Governance](../../docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md) | Normative baseline DEV30                | v1.0        |
| [Architecture Release 1.0](ARCHITECTURE_RELEASE.md)                                              | Official stable release AR01            | v1.0 Stable |
| [Documentation Manifest](../../docs/DOCUMENTATION_MANIFEST.yaml)                                 | CI gate manifest                        | Active      |
| [Engineering Manual](../../docs/ENGINEERING_MANUAL.md)                                           | Engineering workflow                    | Active      |
| [Engineering Blueprint](../../docs/engineering/ENGINEERING_BLUEPRINT.md)                         | Engineering blueprint authority — ENG02 | v1.0        |
| [Repository Architecture](../../docs/engineering/REPOSITORY_ARCHITECTURE.md)                     | Monorepo physical authority — ENG13     | v1.0        |
| [Testing Strategy](../../docs/testing/TESTING_STRATEGY.md)                                       | Test taxonomy                           | Active      |
| [Development Guide](../../DEVELOPMENT.md)                                                        | Developer setup                         | Active      |

### 6.2 Governance tooling (planned)

| Path                                        | Purpose                     |
| ------------------------------------------- | --------------------------- |
| `tools/architecture-baseline/registry/`     | Architecture Registry       |
| `tools/architecture-baseline/contracts/`    | Contract Registry           |
| `tools/architecture-baseline/dependencies/` | Dependency Matrix validator |
| `tools/architecture-baseline/conformance/`  | Conformance checker         |
| `tools/architecture-baseline/audit/`        | Audit Report generator      |

---

## 7. Runtime (DEV03)

### 7.1 Components

| Component                      | Responsibility                   |
| ------------------------------ | -------------------------------- |
| Runtime Host                   | Process lifecycle — DEV03R1      |
| Plugin Manager                 | Plugin discovery · activation    |
| Session Subsystem              | Session host — DEV27 integration |
| Dependency Injection Container | Service registration             |
| Command Router                 | Command/query dispatch           |
| Event Bus                      | Cross-subsystem events           |
| Health Monitor                 | Runtime health                   |
| Recovery Manager               | Failure recovery                 |
| Telemetry Collector            | Metrics — DEV03R9                |
| Audit Logger                   | Audit trail — DEV03R10           |

### 7.2 Pipelines (10)

Startup · Dependency · Plugin · Extension · Runtime · Session · Execution · Monitoring · Recovery · Shutdown

### 7.3 Public APIs (8)

Runtime API · Plugin API · Session API · Command API · Query API · Health API · Telemetry API · Audit API

### 7.4 Package · Tests

| Item    | Path                                                                           |
| ------- | ------------------------------------------------------------------------------ |
| Package | `packages/runtime/`                                                            |
| Tests   | `tests/runtime/` · `tests/integration/runtime/` · `tests/performance/runtime/` |

---

## 8. Core SDK (DEV02)

### 8.1 Modules

| Module                    | DEV   | Graph   | Package path                          |
| ------------------------- | ----- | ------- | ------------------------------------- |
| Intent Orchestration      | DEV20 | `IOG_*` | `core-sdk/intent-orchestration/`      |
| Planning                  | DEV21 | `PLG_*` | `core-sdk/planning/`                  |
| Agent Coordination        | DEV23 | `ACG_*` | `core-sdk/agent-coordination/`        |
| Tool Invocation           | DEV24 | `TIV_*` | `core-sdk/tool-invocation/`           |
| Multi-Agent Collaboration | DEV25 | `MAC_*` | `core-sdk/multi-agent-collaboration/` |
| Conversation              | DEV28 | `CNV_*` | `core-sdk/conversation/`              |
| Human Interaction         | DEV29 | `HIX_*` | `core-sdk/human-interaction/`         |

### 8.2 Core SDK services (canonical)

IntentService · PlanningService · AgentCoordinationService · TaskExecutionService · ToolInvocationService · CollaborationService · ConversationService · InteractionService · WorkflowService · SessionService

### 8.3 Public APIs (16+)

Core SDK API · Intent API · Planning API · Agent API · Task API · Tool API · Collaboration API · Conversation API · Interaction API · Workflow API · Session API · Context API · Memory API · Knowledge API · Reasoning API · Telemetry API

### 8.4 Tests

`tests/unit/core-sdk/` · `tests/integration/core-sdk/` · `tests/runtime/core-sdk/` · per-module paths in §5.1

---

## 9. Rhino (DEV04–DEV07)

| DEV   | Document             | Graph    | Components (key)                                                      | Pipelines                                                | Tests                         |
| ----- | -------------------- | -------- | --------------------------------------------------------------------- | -------------------------------------------------------- | ----------------------------- |
| DEV04 | Rhino Plugin         | `RPG_*`  | Session Controller · Command Router · UI Shell · Panel Manager        | Bootstrap · Command · Observer bind                      | `tests/rhino/`                |
| DEV05 | Rhino Observer       | `ROG_*`  | Event Collector · Canonical Mapper · Subscription Manager             | Capture · Normalize · Dispatch                           | `tests/rhino/observers/`      |
| DEV06 | Rhino Command Engine | `RCG_*`  | Command Validator · Executor · Transaction Manager · Rollback Manager | Validation · Authorization · Execution · Undo · Rollback | `tests/rhino/command-engine/` |
| DEV07 | Rhino Context Sync   | `RCSG_*` | Context Bridge · Snapshot Manager · Diff Engine                       | Sync · Snapshot · Restore                                | `tests/rhino/context-sync/`   |

**App:** `apps/rhino-plugin/` · **Package:** `packages/rhino/`

---

## 10. Grasshopper (DEV08–DEV19)

| DEV   | Document                         | Graph    | Domain                 |
| ----- | -------------------------------- | -------- | ---------------------- |
| DEV08 | Grasshopper Platform             | `GPG_*`  | Platform shell         |
| DEV09 | Definition Model (GDM)           | `GDM_*`  | Canonical graph schema |
| DEV10 | Parametric Semantic Graph (PSG)  | `PSG_*`  | Semantic layer         |
| DEV11 | Definition Lifecycle             | `GDL_*`  | State machine          |
| DEV12 | Execution Model                  | `GEX_*`  | Graph resolution       |
| DEV13 | Parametric Component Model (PCM) | `PCM_*`  | Components             |
| DEV14 | Grasshopper Observer             | `GHO_*`  | Sensory layer          |
| DEV15 | GH Context Sync                  | `GCSG_*` | Context bridge         |
| DEV16 | GH Command Engine                | `GCE_*`  | Motor layer            |
| DEV17 | GH Generation Engine             | `GGE_*`  | Synthesis              |
| DEV18 | GH Analysis Engine               | `GAE_*`  | Evaluation             |
| DEV19 | GH Debug Engine                  | `GDE_*`  | Diagnosis              |

**App:** `apps/grasshopper-platform/` · **Package:** `packages/grasshopper/` (definition · psg · generation · debug · …)

**Combined:** 12 documents · 12 graph schemas · ~96 rules · ~96 pipelines · 12 test suites

---

## 11. Workflow (DEV26)

| Item          | Inventory                                                                                                                         |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Graph         | `WFG_*` Workflow Graph                                                                                                            |
| Components    | Workflow Manager · Registry · Scheduler · Validator · Checkpoint Manager · Recovery Manager · Version Manager · Telemetry · Audit |
| Pipelines (9) | Creation · Validation · Scheduling · Execution · Checkpoint · Recovery · Versioning · Telemetry · Audit                           |
| Models        | Workflow Model · Workflow Graph · Workflow State · Checkpoint · Workflow Policy · Workflow Version                                |
| APIs (6)      | Workflow API · Phase API · Checkpoint API · Recovery API · Registry API · Telemetry API                                           |
| Rules         | DEV26R1–12                                                                                                                        |
| Package       | `packages/workflow/`                                                                                                              |
| Tests         | `tests/workflow/`                                                                                                                 |

---

## 12. Session (DEV27)

| Item          | Inventory                                                                                                      |
| ------------- | -------------------------------------------------------------------------------------------------------------- |
| Graph         | `SES_*` Session Graph                                                                                          |
| Components    | Session Manager · Registry · Context Manager · State Manager · Lifecycle Manager · Monitor · Telemetry · Audit |
| Pipelines (8) | Creation · Initialization · Context Sync · Lifecycle · Recovery · Versioning · Telemetry · Audit               |
| Models        | Session Model · Session Context · Session State · Session Metadata · Session Policy · Session Version          |
| APIs (6)      | Session API · Context API · Lifecycle API · Registry API · Snapshot API · Telemetry API                        |
| Rules         | DEV27R1–12                                                                                                     |
| Package       | `packages/runtime/session/`                                                                                    |
| Tests         | `tests/runtime/session/`                                                                                       |

---

## 13. Conversation (DEV28)

| Item          | Inventory                                                                                                                                                                              |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Graph         | `CNV_*` Conversation Graph                                                                                                                                                             |
| Components    | Conversation Manager · Registry · Context Manager · State Manager · Lifecycle Manager · Message Manager · Timeline Manager · Validator · Monitor · Version Manager · Telemetry · Audit |
| Pipelines (8) | Creation · Message Registration · Context Sync · Lifecycle · Versioning · Telemetry · Archiving · Audit                                                                                |
| Models        | Conversation Model · Message Model · Conversation Context · Conversation State · Conversation Timeline · Conversation Metadata · Conversation Policy · Conversation Version            |
| APIs (6)      | Conversation API · Message API · Timeline API · Lifecycle API · Registry API · Telemetry API                                                                                           |
| Rules         | DEV28R1–12                                                                                                                                                                             |
| Package       | `packages/core-sdk/conversation/`                                                                                                                                                      |
| Tests         | `tests/core-sdk/conversation/`                                                                                                                                                         |

---

## 14. Human Interaction (DEV29)

| Item           | Inventory                                                                                                                                                                                                     |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Graph          | `HIX_*` Human Interaction Graph                                                                                                                                                                               |
| Components     | Interaction Manager · Registry · Context Manager · Input Normalizer · Output Composer · Policy Manager · Accessibility Manager · Channel Adapter Manager · Monitor · Telemetry · Audit · Experience Validator |
| Pipelines (8)  | Input Reception · Normalization · Validation · Conversation Routing · Output Composition · Accessibility · Telemetry · Audit                                                                                  |
| Models         | Interaction Model · Interaction Context · Input Model · Output Model · Interaction State · Interaction Policy · Interaction Metadata · Interaction Session                                                    |
| Modalities (8) | Text · Voice · Image · Video · Document · Gesture · Mixed · Future                                                                                                                                            |
| Channels (8)   | Desktop · Web · Mobile · CLI · API · Plugin · Embedded · Future                                                                                                                                               |
| APIs (6)       | Interaction API · Input API · Output API · Channel API · Accessibility API · Telemetry API                                                                                                                    |
| Rules          | DEV29R1–12                                                                                                                                                                                                    |
| Package        | `packages/core-sdk/human-interaction/`                                                                                                                                                                        |
| Tests          | `tests/core-sdk/human-interaction/`                                                                                                                                                                           |

---

## 15. Cognitive Pipeline — Full Integration Map

```
Human User · Briefing sources (PDF · email · RFP · …)
    → DOC01 Briefing Intelligence (BIR_*)
    → DEC01 Decision Intelligence (DEC_*) — criteria · MCDA · commitment
    → DEC02 Architectural Decision Engine (ADE_*) — POST-IT 03 · 05 · 12
    → DEC03 Multi-Criteria Evaluation (MCE_*) — AHP · Pareto
    → DEC04 Architectural Constraint Engine (CON_*) — conflict resolution
    → DEC05 Optimization Engine (OPT_*) — GA · NSGA-II
    → DEC06 Explainability Engine (XPL_*) — reason chain · audit
    → DEC07 Capability Routing (CRT_*) — agent · tool · software · pipeline
    → DEC08 Architectural Intent Language (AIL_*) — platform-neutral contract
    → INT01 Architecture Intelligence (INT_*) — ontology · taxonomy · POST-IT 05
    → INT02 Terrain Intelligence (TER_*) — topography · GIS · POST-IT 06
    → INT03 Solar Intelligence (SOL_*) — insolation · POST-IT 07
    → INT04 Climate Intelligence (CLI_*) — bioclimatic · POST-IT 08
    → INT05 Regulatory Intelligence (REG_*) — norms · POST-IT 09
    → DES01 Architectural Design Process (DES-F*) — POST-IT 05 · 12
    → DES02 Computational Design (CD_*) — POST-IT 04 · 11
    → DES03 Site Planning (SP_*) — INT02–05 unification
    → DES06 Style Principles (ST_*) — formal vocabulary · anti-copy
    → KRN01 Core Runtime (KRN_CORE_*) — POST-IT 02 · 03 · 11 · 12
    → KRN02 Agent Orchestrator · KRN03 Workflow · KRN04 Exec Graph
    → KRN05 State Machine · KRN06 Scheduler · KRN07 Dependencies
    → KRN08 Context · KRN09 Capability Registry · KRN10 Plugins
    → MEM01 Project Memory (MEM_*) — POST-IT 10 · 11 · 12
    → MEM02–MEM10 Memory Engines
    → DEV29 Human Interaction (HIX_*)
    → DEV27 Session (SES_*)
    → DEV28 Conversation (CNV_*)
    → DEV20 Intent Orchestration (IOG_*)
    → DEV26 Workflow (WFG_*)
    → DEV21 Planning (PLG_*)
    → DEV23 Agent Coordination (ACG_*)
    → DEV22 Task Execution (TEX_*)
    ↔ AUT01 Autonomous Execution (AUT_*) — cycle · states · validation · rollback
    ↔ AUT02 Rhino Agent (RAH_*) — AUT-RH · modeling · validation
    ↔ AUT03 Grasshopper Agent (GAH_*) — AUT-GH · graph · repair
    ↔ AUT04 Rhino execution (AUT04_*) — execution
    ↔ AUT05 Grasshopper execution (AUT05_*) — execution
    ↔ AUT06 Revit execution (AUT06_*) — execution
    ↔ AUT07 QGIS execution (AUT07_*) — execution
    ↔ AUT08 AutoCAD execution (AUT08_*) — execution
    ↔ AUT09 3ds Max execution (AUT09_*) — execution
    ↔ AUT10 Render pipeline (AUT10_*) — execution
    ↔ AUT11 Document generation (AUT11_*) — execution
    ↔ AUT12 BIM coordination (AUT12_*) — execution
    ↔ AUT13 Validation execution (AUT13_*) — execution
    ↔ AUT14 OpenAI Cognitive Runtime (OCR_*) — inference · tool proposals
    ↔ AUT15 Software Orchestrator (SOR_*) — multi-software pipeline · handoffs
    ↔ DEC01 Decision Intelligence (DEC_*) — decision · trade-offs · handoff AUT
    ↔ DEC02 Capability Routing (CRT_*) — registry · matching · SOR blueprint
    ↔ DEC03 Architectural Intent Language (AIL_*) — reasoning ↔ execution contract
    ↔ INT01 Architecture Intelligence (INT_*) — knowledge domain · POST-IT 05
    ↔ INT02–05 Site · Solar · Climate · Regulatory (TER/SOL/CLI/REG_*) — POST-IT 06–09
    → DEV25 Multi-Agent Collaboration (MAC_*)
    → DEV24 Tool Invocation (TIV_*)
    → DEV03 Runtime (RTG_*)
    → DEV06 Rhino Command (RCG_*) · DEV16 GH Command (GCE_*)
    → DEV17 Generation (GGE_*) · DEV18 Analysis (GAE_*) · DEV19 Debug (GDE_*)
    ↕ CA-01 Cognitive (COG_*) · CA-02 Knowledge (USG) · CA-03 Memory (MEM_*)
    ↕ CA-04 Reasoning (REA_*) · CA-05 Multi-Agent (ACO_*) · CA-06 OS (OPG_*)
    → DEV30 Baseline (BLG_*) · AR01 Release
```

---

## 16. All Graph Schemas (36)

### 16.1 Development graphs (30)

| Prefix   | Graph name                      | DEV   |
| -------- | ------------------------------- | ----- |
| `DEV_*`  | Development Graph               | DEV01 |
| `SDK_*`  | Core SDK Graph                  | DEV02 |
| `RTG_*`  | Runtime Graph                   | DEV03 |
| `RPG_*`  | Rhino Plugin Graph              | DEV04 |
| `ROG_*`  | Observer Graph                  | DEV05 |
| `RCG_*`  | Command Graph                   | DEV06 |
| `RCSG_*` | Context Graph                   | DEV07 |
| `GPG_*`  | Grasshopper Platform Graph      | DEV08 |
| `GDM_*`  | Definition Graph                | DEV09 |
| `PSG_*`  | Parametric Semantic Graph       | DEV10 |
| `GDL_*`  | Definition Lifecycle Graph      | DEV11 |
| `GEX_*`  | Grasshopper Execution Graph     | DEV12 |
| `PCM_*`  | Parametric Component Graph      | DEV13 |
| `GHO_*`  | Grasshopper Observer Graph      | DEV14 |
| `GCSG_*` | GH Context Sync Graph           | DEV15 |
| `GCE_*`  | Grasshopper Command Graph       | DEV16 |
| `GGE_*`  | Grasshopper Generation Graph    | DEV17 |
| `GAE_*`  | Grasshopper Analysis Graph      | DEV18 |
| `GDE_*`  | Grasshopper Debug Graph         | DEV19 |
| `IOG_*`  | Intent Orchestration Graph      | DEV20 |
| `PLG_*`  | Planning Graph                  | DEV21 |
| `TEX_*`  | Task Execution Graph            | DEV22 |
| `ACG_*`  | Agent Coordination Graph        | DEV23 |
| `TIV_*`  | Tool Invocation Graph           | DEV24 |
| `MAC_*`  | Multi-Agent Collaboration Graph | DEV25 |
| `WFG_*`  | Workflow Graph                  | DEV26 |
| `SES_*`  | Session Graph                   | DEV27 |
| `CNV_*`  | Conversation Graph              | DEV28 |
| `HIX_*`  | Human Interaction Graph         | DEV29 |
| `BLG_*`  | Baseline Graph                  | DEV30 |

### 16.2 Cognitive graphs (6)

| Prefix  | Graph name                | CA    |
| ------- | ------------------------- | ----- |
| `COG_*` | Cognitive Graph           | CA-01 |
| `USG`   | Unified Semantic Graph    | CA-02 |
| `MEM_*` | Memory Graph              | CA-03 |
| `REA_*` | Reasoning Graph           | CA-04 |
| `ACO_*` | Agent Collaboration Graph | CA-05 |
| `OPG_*` | Operating Graph           | CA-06 |

---

## 17. All Packages (33 planned + 7 Core SDK modules)

### 17.1 Monorepo packages (33)

`core-sdk` · `core` · `context` · `memory` · `knowledge` · `reasoning` · `planning` · `orchestration` · `agents` · `runtime` · `workflow` · `communication` · `archviz` · `geometry` · `rhino` · `grasshopper` · `simulation` · `materials` · `lighting` · `construction` · `engineering` · `digital-twin` · `regulatory` · `validation` · `shared` · `interfaces` · `events` · `logging` · `security` · `configuration` · `telemetry`

### 17.2 Core SDK modules (7)

`intent-orchestration/` · `planning/` · `agent-coordination/` · `tool-invocation/` · `multi-agent-collaboration/` · `conversation/` · `human-interaction/`

### 17.3 Current implementation (`src/` — Sprint 2)

| Module               | Status                                                                                      |
| -------------------- | ------------------------------------------------------------------------------------------- |
| `src/atlas/`         | Implemented — project_brain · intent_engine · knowledge_model · reasoning · design_language |
| `src/platform/`      | Partial — workflow · genome · studio_brain · human_actors · knowledge_repository            |
| `src/shared/`        | Implemented — domain · di                                                                   |
| `src/ai_gateway/`    | Partial — llm · embeddings                                                                  |
| `src/nexus/`         | Scaffold — adapters                                                                         |
| `src/orion/`         | Scaffold                                                                                    |
| `src/lumen/`         | Scaffold                                                                                    |
| `src/design_critic/` | Scaffold                                                                                    |

---

## 18. All Rules (360 frozen)

Every DEV document defines **12 inviolable rules** (R1–R12):

| Range       | Rules                     | Count   |
| ----------- | ------------------------- | ------- |
| DEV01R1–R12 | Monorepo                  | 12      |
| DEV02R1–R12 | Core SDK                  | 12      |
| DEV03R1–R12 | Runtime                   | 12      |
| DEV04R1–R12 | Rhino Plugin              | 12      |
| DEV05R1–R12 | Rhino Observer            | 12      |
| DEV06R1–R12 | Rhino Command Engine      | 12      |
| DEV07R1–R12 | Rhino Context Sync        | 12      |
| DEV08R1–R12 | Grasshopper Platform      | 12      |
| DEV09R1–R12 | Definition Model          | 12      |
| DEV10R1–R12 | PSG                       | 12      |
| DEV11R1–R12 | Definition Lifecycle      | 12      |
| DEV12R1–R12 | Execution Model           | 12      |
| DEV13R1–R12 | PCM                       | 12      |
| DEV14R1–R12 | GH Observer               | 12      |
| DEV15R1–R12 | GH Context Sync           | 12      |
| DEV16R1–R12 | GH Command Engine         | 12      |
| DEV17R1–R12 | GH Generation             | 12      |
| DEV18R1–R12 | GH Analysis               | 12      |
| DEV19R1–R12 | GH Debug                  | 12      |
| DEV20R1–R12 | Intent Orchestration      | 12      |
| DEV21R1–R12 | Planning                  | 12      |
| DEV22R1–R12 | Task Execution            | 12      |
| DEV23R1–R12 | Agent Coordination        | 12      |
| DEV24R1–R12 | Tool Invocation           | 12      |
| DEV25R1–R12 | Multi-Agent Collaboration | 12      |
| DEV26R1–R12 | Workflow                  | 12      |
| DEV27R1–R12 | Session                   | 12      |
| DEV28R1–R12 | Conversation              | 12      |
| DEV29R1–R12 | Human Interaction         | 12      |
| DEV30R1–R12 | Architecture Baseline     | 12      |
| **Total**   |                           | **360** |

---

## 19. All Tests

### 19.1 Planned test suites (32)

| Suite                                       | DEV ref  |
| ------------------------------------------- | -------- |
| `tests/core-sdk/intent-orchestration/`      | DEV20    |
| `tests/core-sdk/planning/`                  | DEV21    |
| `tests/core-sdk/agent-coordination/`        | DEV23    |
| `tests/core-sdk/tool-invocation/`           | DEV24    |
| `tests/core-sdk/multi-agent-collaboration/` | DEV25    |
| `tests/core-sdk/conversation/`              | DEV28    |
| `tests/core-sdk/human-interaction/`         | DEV29    |
| `tests/workflow/`                           | DEV26    |
| `tests/runtime/`                            | DEV03    |
| `tests/runtime/session/`                    | DEV27    |
| `tests/runtime/task-execution/`             | DEV22    |
| `tests/rhino/`                              | DEV04    |
| `tests/rhino/observers/`                    | DEV05    |
| `tests/rhino/command-engine/`               | DEV06    |
| `tests/rhino/context-sync/`                 | DEV07    |
| `tests/grasshopper/`                        | DEV08    |
| `tests/grasshopper/definition/`             | DEV09    |
| `tests/grasshopper/psg/`                    | DEV10    |
| `tests/grasshopper/pcm/`                    | DEV13    |
| `tests/grasshopper/lifecycle/`              | DEV11    |
| `tests/grasshopper/execution/`              | DEV12    |
| `tests/grasshopper/observers/`              | DEV14    |
| `tests/grasshopper/context-sync/`           | DEV15    |
| `tests/grasshopper/command-engine/`         | DEV16    |
| `tests/grasshopper/generation/`             | DEV17    |
| `tests/grasshopper/analysis/`               | DEV18    |
| `tests/grasshopper/debug/`                  | DEV19    |
| `tests/governance/architecture-baseline/`   | DEV30    |
| `tests/architecture/`                       | DEV01    |
| `tests/unit/`                               | MONOREPO |
| `tests/integration/`                        | MONOREPO |
| `tests/performance/`                        | MONOREPO |

### 19.2 Current implementation (Sprint 2)

| Path                                     | Coverage                                                  |
| ---------------------------------------- | --------------------------------------------------------- |
| `tests/unit/atlas/project_brain/`        | Project Brain domain · application · infrastructure · api |
| `tests/unit/shared/domain/`              | Shared domain primitives                                  |
| `tests/integration/atlas/project_brain/` | Integration tests                                         |

---

## 20. All Integrations

### 20.1 Cross-document integration matrix

| From                     | To                       | Contract                   |
| ------------------------ | ------------------------ | -------------------------- |
| DEV29 Human Interaction  | DEV28 Conversation       | Normalized input → Message |
| DEV28 Conversation       | DEV20 Intent             | Message → Execution Plan   |
| DEV27 Session            | DEV28 Conversation       | session_id scope           |
| DEV20 Intent             | DEV26 Workflow           | Execution Plan             |
| DEV26 Workflow           | DEV21 Planning           | Phase → Execution Graph    |
| DEV21 Planning           | DEV23 Agent Coordination | Task → Agent               |
| DEV23 Agent Coordination | DEV22 Task Execution     | Assigned graph             |
| DEV22 Task Execution     | DEV25 Collaboration      | Multi-agent scope          |
| DEV25 Collaboration      | DEV24 Tool Invocation    | Capability → Tool          |
| DEV24 Tool Invocation    | DEV03 Runtime            | Tool dispatch              |
| DEV03 Runtime            | DEV06/DEV16              | Command execution          |
| DEV08 Platform           | DEV09–19                 | Parametric stack           |
| DEV04 Plugin             | DEV29                    | Channel adapter            |
| CA-01 Cognitive          | CA-02→06                 | Layer integration          |
| DEV30 Baseline           | All CA + DEV             | Normative reference        |
| AR01 Release             | DEV30                    | Freeze v1.0                |

### 20.2 Governance integrations

| System                      | Integration                       |
| --------------------------- | --------------------------------- |
| Executive Directive 001     | 96 authorized documents           |
| GOVERNANCE.md               | Hierarchy #1–42                   |
| DOCUMENTATION_MANIFEST.yaml | Tier-1 gate — 36+ normative paths |
| Architecture Index          | CA + DEV catalog                  |
| Development Index           | DEV catalog + release link        |
| Testing Strategy            | Per-DEV test gates                |
| Engineering Manual          | Workflow references               |
| C4 Model                    | Code organization mapping         |

---

## 21. Official Contracts (18)

Core SDK · Runtime · Rhino Platform · Grasshopper Platform · Intent · Workflow · Planning · Agent Coordination · Task Execution · Tool Invocation · Multi-Agent Collaboration · Session · Conversation · Human Interaction · Memory · Knowledge · Cognition · Architecture Baseline

_Source: [DEV30 §8](../../docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md)_

---

## 22. Release Artifacts

| Artifact               | Location                                           |
| ---------------------- | -------------------------------------------------- |
| Architecture Baseline  | DEV30                                              |
| Architecture Release   | [ARCHITECTURE_RELEASE.md](ARCHITECTURE_RELEASE.md) |
| Architecture Inventory | This document                                      |
| Contract Registry      | DEV30 §8                                           |
| Dependency Matrix      | DEV30 §9                                           |
| Conformance Report     | [CONFORMANCE_REPORT.md](CONFORMANCE_REPORT.md)     |
| Compatibility Report   | AR01 §12                                           |
| Audit Report           | DEV30 §12 · AR01 §13                               |

---

## 23. Final Statistics — Architecture Release 1.0

```
┌─────────────────────────────────────────────────────────────┐
│           PE AI STUDIO — ARCHITECTURE INVENTORY 1.0          │
├─────────────────────────────────────────────────────────────┤
│  36  normative documents     (CA-01→06 · DEV-01→30)         │
│  36  graph schemas           (30 DEV + 6 CA)                │
│  33  monorepo packages       (+ 7 Core SDK modules)         │
│   6  planned applications                                   │
│ ~312  official components                                   │
│ ~248  canonical models                                      │
│ ~248  official pipelines                                    │
│ ~186  public APIs                                           │
│ 360  frozen rules            (DEVxxR1–R12 × 30)             │
│ ~300  development principles (DEVxxP1–P10 × 30)            │
│  32  planned test suites                                    │
│  18  official contracts                                     │
│ 420+ integration cross-links                                │
├─────────────────────────────────────────────────────────────┤
│  100%  governed              (GOVERNANCE + ED-001)          │
│  100%  versioned              (Document ID per doc)          │
│  100%  cross-linked           (§19 Integration per DEV)     │
│  100%  auditable              (DEV30 §12 checklist)         │
│  100%  baseline compatible    (Release 1.0 Stable)          │
└─────────────────────────────────────────────────────────────┘
```

---

## Document History

| Version | Date       | Author                   | Changes                                      |
| ------- | ---------- | ------------------------ | -------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Architecture Inventory — Release 1.0 |

## Related Documents

| Document                                                                                         | Relationship               |
| ------------------------------------------------------------------------------------------------ | -------------------------- |
| [Architecture Release 1.0](ARCHITECTURE_RELEASE.md)                                              | Parent release — AR01      |
| [Dependency Matrix](DEPENDENCY_MATRIX.md)                                                        | Contract dependencies      |
| [Public Contract Registry](PUBLIC_CONTRACT_REGISTRY.md)                                          | Public contracts           |
| [Public Contract Registry](PUBLIC_CONTRACT_REGISTRY.md)                                          | Public contracts           |
| [Releases Index](../README.md)                                                                   | Navigation                 |
| [Architecture Baseline & Governance](../../docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md) | Baseline authority — DEV30 |
| [Governance](../../docs/GOVERNANCE.md)                                                           | Documentation hierarchy    |
| [Monorepo Architecture](../../docs/development/MONOREPO_ARCHITECTURE.md)                         | Package inventory — DEV01  |
