# Architecture Documentation

## Document Metadata

| Field                      | Value                                                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Version**                | 2.61                                                                                                         |
| **Status**                 | Active                                                                                                       |
| **Architecture Version**   | 1.0                                                                                                          |
| **Implementation Version** | Sprint 2                                                                                                     |
| **Related Sprint**         | 2                                                                                                            |
| **Related ADRs**           | ADR-0001, ADR-0003, ADR-0013, ADR-0015, ADR-0017, ADR-0018, ADR-0020, ADR-0024, ADR-0025, ADR-0026, ADR-0027 |
| **Owner**                  | Architecture team                                                                                            |
| **Last Reviewed**          | 2026-07-23                                                                                                   |

**Document type:** Official architecture navigation index  
**Audience:** Architects, senior engineers, technical leads

This is the **landing page for every architect** working on PE AI Studio. Start here to navigate authority documents, layer references, structural views, decisions, and implementation status.

---

## How to read this documentation

Architecture knowledge is organized in layers of authority. When documents conflict, resolve in this order:

```
1. Constitution          → inviolable principles (never overridden)
2. Architecture Bible    → frozen v1.0 specification
3. ADRs                  → evolving decisions that extend or refine the Bible
4. Layer architecture    → implementation-layer reference (this folder)
5. C4 Model              → structural zoom levels
6. Sprint validation     → current implementation status
```

**Rule:** No architectural change without an ADR. See [Architecture Governance](#architecture-governance). Documentation freshness: [DOCUMENTATION_GOVERNANCE.md](../DOCUMENTATION_GOVERNANCE.md).

---

## Documentation freshness

| Document                                                   | Purpose                                                    |
| ---------------------------------------------------------- | ---------------------------------------------------------- |
| [Documentation Governance](../DOCUMENTATION_GOVERNANCE.md) | Metadata standard, review workflows, Documentation Gate    |
| [Implementation Version](../IMPLEMENTATION_VERSION.md)     | Single source of truth for sprint / implementation version |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)   | Tier-1 document list for `make docs-check`                 |

```bash
make docs-check    # Phase 1 — local + sprint close (optional CI warning)
```

---

## Current implementation status

| Metric                          | Value                                             |
| ------------------------------- | ------------------------------------------------- |
| **Sprint**                      | 1.4 complete                                      |
| **Bounded context implemented** | Project Brain (`atlas/project_brain/`)            |
| **Layers implemented**          | Domain, Application, Infrastructure, Presentation |
| **Tests**                       | 142 passing (`make ci`)                           |
| **Next sprint**                 | 2 — persistent repository (SQLite / PostgreSQL)   |

Authoritative status: [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md)

---

## Constitution

The five inviolable principles governing every architectural and implementation decision.

| Document                              | Purpose                                                                                                             |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| [Constitution](../00_Constitution.md) | Knowledge before geometry; human authorship; traceability; execution engines subordinate; AI assists never replaces |

All layers, engines, and ADRs must comply. No exception without CTO approval.

**Related:** [Vision](../01_Vision.md) · [Product Principles](../02_Product_Principles.md) · [Technical Blueprint](../03_Technical_Blueprint.md)

---

## Software Architecture Bible

The single source of truth for Architecture v1.0 — frozen, CTO-approved.

| Document                                                         | Purpose                                                                                                |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| [Software Architecture Bible](../Software_Architecture_Bible.md) | 30 chapters: domain model, engines, Clean Architecture, folder organization, dependency rules, roadmap |

The Bible describes **what the platform is** and **how it is structured**. It contains no production code. Layer architecture documents in this folder describe **how Sprint 1.4 implements** the Bible for Project Brain.

**Key chapters for implementers:**

| Chapter | Topic               |
| ------- | ------------------- |
| Ch. 8   | Project Brain       |
| Ch. 19  | Clean Architecture  |
| Ch. 20  | Folder Organization |
| Ch. 21  | Dependency Rules    |

---

## C4 Model

Structural views at four zoom levels — from system context to code organization.

| Level                 | Document                                                 | Audience           |
| --------------------- | -------------------------------------------------------- | ------------------ |
| Index                 | [C4 Model](../c4/README.md)                              | Everyone           |
| 1 — System Context    | [01-system-context.md](../c4/01-system-context.md)       | Everyone           |
| 2 — Containers        | [02-containers.md](../c4/02-containers.md)               | Architects, DevOps |
| 3 — Components        | [03-components.md](../c4/03-components.md)               | Developers         |
| 4 — Code Organization | [04-code-organization.md](../c4/04-code-organization.md) | Implementers       |

Level 4 reflects Sprint 1.4: Project Brain fully implemented; other bounded contexts scaffold-only.

---

## Architecture Decision Records (ADRs)

The mechanism for evolving Architecture v1.0 beyond the Bible.

| Document                         | Purpose                                      |
| -------------------------------- | -------------------------------------------- |
| [ADR Index](../../adr/README.md) | All accepted ADRs with Bible chapter mapping |

### ADRs governing the implemented stack

| ADR                                                                   | Decision                                |
| --------------------------------------------------------------------- | --------------------------------------- |
| [ADR-0001](../../adr/0001-clean-architecture-layers.md)               | Four-layer Clean Architecture           |
| [ADR-0003](../../adr/0003-project-brain-central-aggregate.md)         | Project Brain as central aggregate      |
| [ADR-0013](../../adr/0013-event-driven-inter-engine-communication.md) | Event-driven inter-engine communication |
| [ADR-0015](../../adr/0015-human-actors-authorship-preservation.md)    | Human authorship preservation           |
| [ADR-0017](../../adr/0017-immutable-decisions-traceability.md)        | Immutable decisions                     |
| [ADR-0018](../../adr/0018-geometry-references-not-domain-geometry.md) | Geometry references, not geometry       |
| [ADR-0020](../../adr/0020-shared-kernel-layer-structure.md)           | Shared kernel layer structure           |
| [ADR-0024](../../adr/0024-remove-shared-utils.md)                     | No shared/utils package                 |
| [ADR-0025](../../adr/0025-presentation-layer.md)                      | Presentation Layer rules                |
| [ADR-0026](../../adr/0026-no-shared-contracts-layer.md)               | No shared/contracts layer               |
| [ADR-0027](../../adr/0027-repository-port-placement.md)               | Repository ports in domain/ports/       |

**Process:** RFC → Discussão → ADR → Implementação

---

## Layer Architecture

Official reference documents for each Clean Architecture layer within Project Brain. Read in dependency order when onboarding.

```
Presentation  →  Application  →  Domain  ←  Infrastructure
```

| Layer              | Document                                                      | Status   |
| ------------------ | ------------------------------------------------------------- | -------- |
| **Presentation**   | [API Architecture](API_ARCHITECTURE.md)                       | Complete |
| **Application**    | [Application Architecture](APPLICATION_ARCHITECTURE.md)       | Complete |
| **Domain**         | [Domain Architecture](DOMAIN_ARCHITECTURE.md)                 | Complete |
| **Infrastructure** | [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) | Complete |

### Quick layer guide

| Layer          | Answers                                             | Must never                                        |
| -------------- | --------------------------------------------------- | ------------------------------------------------- |
| Presentation   | _How does the outside world talk to Project Brain?_ | Business rules, persistence, entity serialization |
| Application    | _What operation is requested, in what order?_       | HTTP, invariant logic, adapter construction       |
| Domain         | _What is true about a project?_                     | Frameworks, databases, external APIs              |
| Infrastructure | _How are port contracts fulfilled?_                 | Business rules, HTTP, use case orchestration      |

Cross-cutting topics covered across layer docs: DTO isolation, composition root, dependency injection, error mapping, non-goals, design principles, future evolution.

---

## Cognitive Architecture

The **maximum authority** on how all cognitive engines operate as one integrated intelligent system. Normative scope defined in [Architecture Baseline & Governance](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md) (DEV30).

| Document                                                                                                | Purpose                                                                                             |
| ------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| [**Cognitive Architecture**](COGNITIVE_ARCHITECTURE.md)                                                 | **System cognitive architecture** — six layers, unified workflow, Cognitive Graph (CA-PEAI-2026)    |
| [**Knowledge Graph Architecture**](KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                     | **Semantic knowledge architecture** — USG, specialized graphs, ontologies (KGA-PEAI-2026)           |
| [**Memory Architecture**](MEMORY_ARCHITECTURE.md)                                                       | **Cognitive memory architecture** — types, cycle, consolidation, forgetting (MA-PEAI-2026)          |
| [**Reasoning Architecture**](REASONING_ARCHITECTURE.md)                                                 | **Cognitive reasoning architecture** — hypotheses, evidence, confidence L0–L5 (RA-PEAI-2026)        |
| [**Multi-Agent Orchestration Architecture**](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)                 | **Multi-agent collaboration** — agents, consensus, modes A–F (MAOA-PEAI-2026)                       |
| [**PE AI Studio Operating System**](PE_AI_STUDIO_OPERATING_SYSTEM.md)                                   | **Cognitive operating system** — managers, sessions, states, Operating Graph (PAOS-PEAI-2026)       |
| [**Briefing Intelligence Architecture**](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                         | **Briefing Intelligence** — comprehension · inference · questions · strategy (DOC01-PEAI-2026)      |
| [**Autonomous Execution Architecture**](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                           | **Autonomous Execution** — digital architect workflow · states · rollback · audit (AUT01-PEAI-2026) |
| [**Rhino Autonomous Agent Architecture**](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                       | **Rhino Autonomous Agent** — AUT-RH · modeling · validation · recovery (AUT02-PEAI-2026)            |
| [**Grasshopper Autonomous Agent Architecture**](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)           | **Grasshopper Autonomous Agent** — AUT-GH · graph · execution · repair (AUT03-PEAI-2026)            |
| [**Rhino Execution Engine Architecture**](RHINO_EXECUTION_ENGINE_ARCHITECTURE.md)                       | **Rhino Execution Engine** — modeling · commands · validation (AUT04-PEAI-2026)                     |
| [**Grasshopper Execution Engine Architecture**](GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md)           | **Grasshopper Execution Engine** — definitions · compute · repair (AUT05-PEAI-2026)                 |
| [**Revit Execution Engine Architecture**](REVIT_EXECUTION_ENGINE_ARCHITECTURE.md)                       | **Revit Execution Engine** — BIM execution · coordination (AUT06-PEAI-2026)                         |
| [**QGIS Execution Engine Architecture**](QGIS_EXECUTION_ENGINE_ARCHITECTURE.md)                         | **QGIS Execution Engine** — geospatial analysis · layers (AUT07-PEAI-2026)                          |
| [**AutoCAD Execution Engine Architecture**](AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md)                   | **AutoCAD Execution Engine** — CAD drafting · exports (AUT08-PEAI-2026)                             |
| [**3ds Max Execution Engine Architecture**](THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md)               | **3ds Max Execution Engine** — visualization · scene execution (AUT09-PEAI-2026)                    |
| [**Render Pipeline Engine Architecture**](RENDER_PIPELINE_ENGINE_ARCHITECTURE.md)                       | **Render Pipeline Engine** — render orchestration (AUT10-PEAI-2026)                                 |
| [**Document Generation Engine Architecture**](DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md)               | **Document Generation Engine** — document production (AUT11-PEAI-2026)                              |
| [**BIM Coordination Engine Architecture**](BIM_COORDINATION_ENGINE_ARCHITECTURE.md)                     | **BIM Coordination Engine** — model coordination (AUT12-PEAI-2026)                                  |
| [**Validation Execution Engine Architecture**](VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md)             | **Validation Execution Engine** — rule validation (AUT13-PEAI-2026)                                 |
| [**OpenAI Cognitive Runtime Architecture**](OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                   | **OpenAI Cognitive Runtime** — Responses API · tools · cache · cost (AUT14-PEAI-2026)               |
| [**Software Orchestrator Architecture**](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                         | **Software Orchestrator** — multi-software pipeline · SOR · handoffs (AUT15-PEAI-2026)              |
| [**Decision Intelligence Architecture**](DECISION_INTELLIGENCE_ARCHITECTURE.md)                         | **Decision Intelligence** — criteria · MCDA · commitment (DEC01-PEAI-2026)                          |
| [**Architectural Decision Engine Architecture**](ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)         | **Architectural Decision Engine** — POST-IT 03 · 05 · 12 (DEC02-PEAI-2026)                          |
| [**Multi-Criteria Evaluation Engine Architecture**](MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md)   | **Multi-Criteria Evaluation** — AHP · Pareto · ranking (DEC03-PEAI-2026)                            |
| [**Architectural Constraint Engine Architecture**](ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)     | **Architectural Constraint Engine** — conflicts · propagation (DEC04-PEAI-2026)                     |
| [**Optimization Engine Architecture**](OPTIMIZATION_ENGINE_ARCHITECTURE.md)                             | **Optimization Engine** — GA · NSGA-II · fitness (DEC05-PEAI-2026)                                  |
| [**Explainability Engine Architecture**](EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                         | **Explainability Engine** — reason chain · audit (DEC06-PEAI-2026)                                  |
| [**Capability Routing Architecture**](CAPABILITY_ROUTING_ARCHITECTURE.md)                               | **Capability Routing** — registry · matching · pipeline (DEC07-PEAI-2026)                           |
| [**Architectural Intent Language Architecture**](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)         | **Architectural Intent Language (AIL)** — platform-neutral contract (DEC08-PEAI-2026)               |
| [**Architecture Intelligence Architecture**](ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                 | **Architecture Intelligence** — ontology · taxonomy · POST-IT 05 (INT01-PEAI-2026)                  |
| [**Terrain Intelligence Architecture**](TERRAIN_INTELLIGENCE_ARCHITECTURE.md)                           | **Terrain Intelligence** — topography · GIS · POST-IT 06 (INT02-PEAI-2026)                          |
| [**Solar Intelligence Architecture**](SOLAR_INTELLIGENCE_ARCHITECTURE.md)                               | **Solar Intelligence** — insolation · shading · POST-IT 07 (INT03-PEAI-2026)                        |
| [**Climate Intelligence Architecture**](CLIMATE_INTELLIGENCE_ARCHITECTURE.md)                           | **Climate Intelligence** — bioclimatic · comfort · POST-IT 08 (INT04-PEAI-2026)                     |
| [**Regulatory Intelligence Architecture**](REGULATORY_INTELLIGENCE_ARCHITECTURE.md)                     | **Regulatory Intelligence** — norms · compliance · POST-IT 09 (INT05-PEAI-2026)                     |
| [**Architectural Design Intelligence Architecture**](ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | **Architectural Design Process** — levantamento → execução · POST-IT 05 · 12 (DES01-PEAI-2026)      |
| [**Computational Design Intelligence Architecture**](COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) | **Computational Design** — Grasshopper · parametric · POST-IT 04 · 11 (DES02-PEAI-2026)             |
| [**Site Planning Intelligence Architecture**](SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)               | **Site Planning** — implantation · INT02–05 unification (DES03-PEAI-2026)                           |
| [**Architectural Style Intelligence Architecture**](ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md)   | **Architectural Style Principles** — language · not reproduction (DES06-PEAI-2026)                  |
| [**PE AI Core Runtime Architecture**](PE_AI_CORE_RUNTIME_ARCHITECTURE.md)                               | **Core Runtime Kernel** — POST-IT 02 · 03 · 11 · 12 (KRN01-PEAI-2026)                               |
| [**Agent Orchestrator Kernel Architecture**](AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md)                 | **Agent Orchestrator** — registry · scheduling (KRN02-PEAI-2026)                                    |
| [**Workflow Kernel Architecture**](WORKFLOW_KERNEL_ARCHITECTURE.md)                                     | **Workflow Engine Kernel** — graph · retry · rollback (KRN03-PEAI-2026)                             |
| [**Execution Graph Kernel Architecture**](EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md)                       | **Execution Graph Engine** — DAG · critical path (KRN04-PEAI-2026)                                  |
| [**State Machine Kernel Architecture**](STATE_MACHINE_KERNEL_ARCHITECTURE.md)                           | **State Machine Engine** — formal states (KRN05-PEAI-2026)                                          |
| [**Task Scheduler Kernel Architecture**](TASK_SCHEDULER_KERNEL_ARCHITECTURE.md)                         | **Task Scheduler** — queues · workers · DLQ (KRN06-PEAI-2026)                                       |
| [**Dependency Resolver Kernel Architecture**](DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md)               | **Dependency Resolver** — module graph (KRN07-PEAI-2026)                                            |
| [**Context Kernel Architecture**](CONTEXT_KERNEL_ARCHITECTURE.md)                                       | **Context Engine Kernel** — scopes · propagation (KRN08-PEAI-2026)                                  |
| [**Capability Registry Kernel Architecture**](CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md)               | **Capability Registry** — discovery · metadata (KRN09-PEAI-2026)                                    |
| [**Plugin Manager Kernel Architecture**](PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md)                         | **Plugin Manager** — sandbox · signatures (KRN10-PEAI-2026)                                         |
| [**Project Memory Architecture**](PROJECT_MEMORY_ARCHITECTURE.md)                                       | **Project Memory** — hierarchy · graph · POST-IT 10 · 11 · 12 (MEM01-PEAI-2026)                     |
| [**Knowledge Memory Engine Architecture**](KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)                     | **Knowledge Memory** — domain refs · versioning (MEM02-PEAI-2026)                                   |
| [**Client Memory Engine Architecture**](CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)                           | **Client Memory** — profile · brand · feedback (MEM03-PEAI-2026)                                    |
| [**Design History Engine Architecture**](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)                         | **Design History** — versions · rollback (MEM04-PEAI-2026)                                          |
| [**Semantic Search Engine Architecture**](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)                       | **Semantic Search** — hybrid · ranking (MEM05-PEAI-2026)                                            |
| [**Version Graph Engine Architecture**](VERSION_GRAPH_ENGINE_ARCHITECTURE.md)                           | **Version Graph** — merge · timeline (MEM06-PEAI-2026)                                              |
| [**Embedding Engine Architecture**](EMBEDDING_ENGINE_ARCHITECTURE.md)                                   | **Embedding Engine** — chunk · vectorize (MEM07-PEAI-2026)                                          |
| [**Retrieval Engine Architecture**](RETRIEVAL_ENGINE_ARCHITECTURE.md)                                   | **Retrieval Engine** — policies · context (MEM08-PEAI-2026)                                         |
| [**Memory Optimization Engine Architecture**](MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md)               | **Memory Optimization** — GC · archive (MEM09-PEAI-2026)                                            |
| [**Long-Term Memory Architecture**](LONG_TERM_MEMORY_ARCHITECTURE.md)                                   | **Long-Term Memory** — institutional · patterns (MEM10-PEAI-2026)                                   |
| [AI Cognitive Architecture](../ai/AI_COGNITIVE_ARCHITECTURE.md)                                         | **Cognitive process** — parsing, reasoning, context (companion)                                     |
| [Orchestration Intelligence Engine](../ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                         | Engine coordination — activation, pipeline                                                          |
| [AI Stack Index](../ai/AI_STACK_INDEX.md)                                                               | Engine registry by layer                                                                            |

**Distinction:** `architecture/COGNITIVE_ARCHITECTURE.md` = _system_; `ai/AI_COGNITIVE_ARCHITECTURE.md` = _process_.

---

## Development Architecture

The **maximum authority** on how product source code is organized in the monorepo. Normative scope defined in [Architecture Baseline & Governance](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md) (DEV30).

| Document                                                                                                 | Purpose                                                                          |
| -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| [**Monorepo Architecture**](../development/MONOREPO_ARCHITECTURE.md)                                     | **Code organization** — apps, packages, SDK, boundaries, build (DEV01-PEAI-2026) |
| [**Core SDK Architecture**](../development/CORE_SDK_ARCHITECTURE.md)                                     | **Core SDK** — cognitive nucleus, services, contracts (DEV02-PEAI-2026)          |
| [**Runtime Architecture**](../development/RUNTIME_ARCHITECTURE.md)                                       | **Runtime** — execution host, lifecycle, PAOS operational (DEV03-PEAI-2026)      |
| [**Rhino Plugin Architecture**](../development/RHINO_PLUGIN_ARCHITECTURE.md)                             | **Rhino plugin** — presentation layer (DEV04-PEAI-2026)                          |
| [**Rhino Observer Architecture**](../development/RHINO_OBSERVER_ARCHITECTURE.md)                         | **Rhino Observer** — sensory system (DEV05-PEAI-2026)                            |
| [**Rhino Command Engine Architecture**](../development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)             | **Rhino Command Engine** — motor system (DEV06-PEAI-2026)                        |
| [**Context Synchronization Architecture**](../development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | **Context Synchronization** — cognitive bridge (DEV07-PEAI-2026)                 |
| [**Grasshopper Platform Architecture**](../development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)             | **Grasshopper Platform** — second native platform (DEV08-PEAI-2026)              |
| [**Grasshopper Definition Model**](../development/GRASSHOPPER_DEFINITION_MODEL.md)                       | **Definition Model** — GDM canonical schema (DEV09-PEAI-2026)                    |
| [**Parametric Semantic Graph**](../development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                | **PSG** — semantic parametric layer (DEV10-PEAI-2026)                            |
| [**Definition Lifecycle**](../development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)              | **Definition Lifecycle** — state machine (DEV11-PEAI-2026)                       |
| [**Execution Model**](../development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                        | **Execution Model** — graph resolution (DEV12-PEAI-2026)                         |
| [**Parametric Component Model**](../development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)              | **PCM** — canonical components (DEV13-PEAI-2026)                                 |
| [**Grasshopper Observer**](../development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                          | **Observer** — parametric sensory layer (DEV14-PEAI-2026)                        |
| [**Grasshopper Context Sync**](../development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)       | **Context Sync** — parametric context bridge (DEV15-PEAI-2026)                   |
| [**Grasshopper Command Engine**](../development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)              | **Command Engine** — parametric motor layer (DEV16-PEAI-2026)                    |
| [**Grasshopper Generation Engine**](../development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)        | **Generation Engine** — GDM · PCM · PSG synthesis (DEV17-PEAI-2026)              |
| [**Grasshopper Analysis Engine**](../development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)            | **Analysis Engine** — GDM · PSG evaluation (DEV18-PEAI-2026)                     |
| [**Grasshopper Debug Engine**](../development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                  | **Debug Engine** — parametric diagnosis (DEV19-PEAI-2026)                        |
| [**Intent Orchestration**](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                          | **Intent Orchestration** — user → Execution Plan (DEV20-PEAI-2026)               |
| [**Session Architecture**](../development/SESSION_ARCHITECTURE.md)                                       | **Session** — lifecycle · continuity (DEV27-PEAI-2026)                           |
| [**Conversation Architecture**](../development/CONVERSATION_ARCHITECTURE.md)                             | **Conversation** — dialogue · messages (DEV28-PEAI-2026)                         |
| [**Human Interaction Architecture**](../development/HUMAN_INTERACTION_ARCHITECTURE.md)                   | **Human Interaction** — input/output · channels (DEV29-PEAI-2026)                |
| [**Architecture Baseline & Governance**](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)             | **Architecture Baseline** — contracts · conformance (DEV30-PEAI-2026)            |
| [**Workflow Architecture**](../development/WORKFLOW_ARCHITECTURE.md)                                     | **Workflow** — process orchestration (DEV26-PEAI-2026)                           |
| [**Planning Architecture**](../development/PLANNING_ARCHITECTURE.md)                                     | **Planning** — Execution Plan → Execution Graph (DEV21-PEAI-2026)                |
| [**Agent Coordination Architecture**](../development/AGENT_COORDINATION_ARCHITECTURE.md)                 | **Agent Coordination** — task → agent (DEV23-PEAI-2026)                          |
| [**Task Execution Architecture**](../development/TASK_EXECUTION_ARCHITECTURE.md)                         | **Task Execution** — graph → operations (DEV22-PEAI-2026)                        |
| [**Tool Invocation Architecture**](../development/TOOL_INVOCATION_ARCHITECTURE.md)                       | **Tool Invocation** — capability → tool (DEV24-PEAI-2026)                        |
| [**Multi-Agent Collaboration Architecture**](../development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)   | **Multi-Agent Collaboration** — protocols · consensus (DEV25-PEAI-2026)          |
| [Development Guide](../../DEVELOPMENT.md)                                                                | Local setup and commands                                                         |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                                           | Engineering workflow and standards                                               |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                       | Test taxonomy and CI gates                                                       |
| [C4 Level 4](../c4/04-code-organization.md)                                                              | Current Sprint 2 code baseline                                                   |

**Distinction:** `development/MONOREPO_ARCHITECTURE.md` = _how code is organized_; `architecture/CA-01→06` = _how the system thinks_.

---

## Architecture Releases

Official stable releases that **freeze** the Architecture Baseline.

| Release                                                                                                                                         | Document                                                           | Status                        |
| ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | ----------------------------- |
| [**Architecture Release 1.0**](../../releases/v1.0/ARCHITECTURE_RELEASE.md)                                                                     | **AR01-PEAI-2026** — CA-01→06 · DEV-01→30 · 36 normative documents | **Stable — Official Release** |
| [**Architecture Inventory**](../../releases/v1.0/ARCHITECTURE_INVENTORY.md)                                                                     | Complete inventory — docs · packages · schemas · rules             | **Official — Release 1.0**    |
| [**Dependency Matrix**](../../releases/v1.0/DEPENDENCY_MATRIX.md)                                                                               | Full dependency matrix — 142 edges · 0 cycles                      | **Official — Release 1.0**    |
| [**Public Contract Registry**](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md)                                                                 | Public contracts — 30 · ~186 APIs                                  | **Official — Release 1.0**    |
| [**Conformance Report**](../../releases/v1.0/CONFORMANCE_REPORT.md)                                                                             | Baseline audit — 100% compliance · Certified                       | **Official — Certified**      |
| [**Engineering Governance**](../../docs/engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                                     | Implementation authority — ENG01                                   | **Active — ENG01**            |
| [**Engineering Blueprint**](../../docs/engineering/ENGINEERING_BLUEPRINT.md)                                                                    | Engineering blueprint authority — ENG02                            | **Active — ENG02**            |
| [**Repository Architecture**](../../docs/engineering/REPOSITORY_ARCHITECTURE.md)                                                                | Monorepo physical authority — ENG13                                | **Active — ENG13**            |
| [**Package Architecture**](../../docs/engineering/PACKAGE_ARCHITECTURE.md)                                                                      | Official package registry — ENG03                                  | **Active — ENG03**            |
| [**Build & Workspace Architecture**](../../docs/engineering/BUILD_WORKSPACE_ARCHITECTURE.md)                                                    | pnpm · Turbo · build system — ENG04                                | **Active — ENG04**            |
| [**Dependency Architecture**](../../docs/engineering/DEPENDENCY_ARCHITECTURE.md)                                                                | Dependency graph · import-linter — ENG05                           | **Active — ENG05**            |
| [**Quality Assurance Architecture**](../../docs/engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                  | Quality gates · validation · reports — ENG06                       | **Active — ENG06**            |
| [**Testing Architecture**](../../docs/engineering/TESTING_ARCHITECTURE.md)                                                                      | Test types · matrix · layout — ENG07                               | **Active — ENG07**            |
| [**Release Engineering Architecture**](../../docs/engineering/RELEASE_ENGINEERING_ARCHITECTURE.md)                                              | Release lifecycle · semver · pipelines — ENG08                     | **Active — ENG08**            |
| [**Security Architecture**](../../docs/engineering/SECURITY_ARCHITECTURE.md)                                                                    | Supply chain · SBOM · secrets · gates — ENG09                      | **Active — ENG09**            |
| [**Observability Architecture**](../../docs/engineering/OBSERVABILITY_ARCHITECTURE.md)                                                          | Logging · metrics · tracing · alerting — ENG10                     | **Active — ENG10**            |
| [**Performance Engineering Architecture**](../../docs/engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                      | Performance budgets · profiling · benchmarks — ENG11               | **Active — ENG11**            |
| [**Developer Experience Architecture**](../../docs/engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                            | Onboarding · CLI · templates · IDE — ENG12                         | **Active — ENG12**            |
| [**Core SDK Implementation Architecture**](../../docs/implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | Executable Core SDK · DI · lifecycle — IMP01                       | **Active — IMP01**            |
| [**Runtime Implementation Architecture**](../../docs/implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | Runtime host · bootstrap · health — IMP02                          | **Active — IMP02**            |
| [**Memory Engine Implementation Architecture**](../../docs/implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Memory store · index · snapshots — IMP03                           | **Active — IMP03**            |
| [**Knowledge Engine Implementation Architecture**](../../docs/implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Knowledge graph · query · inference — IMP04                        | **Active — IMP04**            |
| [**Intent Engine Implementation Architecture**](../../docs/implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Intent parse · classify · resolve — IMP05                          | **Active — IMP05**            |
| [**Workflow Engine Implementation Architecture**](../../docs/implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Workflow compose · templates — IMP06                               | **Active — IMP06**            |
| [**Planning Engine Implementation Architecture**](../../docs/implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Plan generation · dependencies — IMP07                             | **Active — IMP07**            |
| [**Task Execution Engine Implementation Architecture**](../../docs/implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | Task execution · queue · recovery — IMP08                          | **Active — IMP08**            |
| [**Agent Coordination Engine Implementation Architecture**](../../docs/implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Agent assignment · sync — IMP09                                    | **Active — IMP09**            |
| [**Tool Invocation Engine Implementation Architecture**](../../docs/implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Tool registry · invoke · audit — IMP10                             | **Active — IMP10**            |
| [**Session Engine Implementation Architecture**](../../docs/implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Session lifecycle · recovery — IMP11                               | **Active — IMP11**            |
| [**Conversation Engine Implementation Architecture**](../../docs/implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | Conversation flow · history — IMP12                                | **Active — IMP12**            |
| [**Human Interaction Engine Implementation Architecture**](../../docs/implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | Interaction flow · accessibility — IMP13                           | **Active — IMP13**            |
| [Releases Index](../../releases/README.md)                                                                                                      | All architecture releases                                          | Navigation                    |

**Authority:** [Architecture Baseline & Governance](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md) (DEV30) defines scope. [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) (AR01) **publishes and freezes** Baseline v1.0.

---

## Kernel Runtime (KRN)

The **PE AI Core Runtime** and kernel siblings (KRN01–KRN10) define the **execution nucleus** — boot · DI · agents · workflows · graphs · state · scheduling · context · capabilities · plugins. See [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) (KRN01).

| Document                                                                              | Purpose             |
| ------------------------------------------------------------------------------------- | ------------------- |
| [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md)                 | Core kernel — KRN01 |
| [Agent Orchestrator Kernel Architecture](AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md)   | KRN02               |
| [Workflow Kernel Architecture](WORKFLOW_KERNEL_ARCHITECTURE.md)                       | KRN03               |
| [Execution Graph Kernel Architecture](EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md)         | KRN04               |
| [State Machine Kernel Architecture](STATE_MACHINE_KERNEL_ARCHITECTURE.md)             | KRN05               |
| [Task Scheduler Kernel Architecture](TASK_SCHEDULER_KERNEL_ARCHITECTURE.md)           | KRN06               |
| [Dependency Resolver Kernel Architecture](DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md) | KRN07               |
| [Context Kernel Architecture](CONTEXT_KERNEL_ARCHITECTURE.md)                         | KRN08               |
| [Capability Registry Kernel Architecture](CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md) | KRN09               |
| [Plugin Manager Kernel Architecture](PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md)           | KRN10               |

**Distinction:** KRN executes cognitive architecture — **no architectural knowledge**. DEV03 hosts runtime packages; IMP02 implements host.

---

## Execution Engines (AUT)

The execution engine family (AUT04–AUT13) provides software-specific and cross-platform execution under [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) (AUT01).

| Document                                                                                  | Purpose |
| ----------------------------------------------------------------------------------------- | ------- |
| [Rhino Execution Engine Architecture](RHINO_EXECUTION_ENGINE_ARCHITECTURE.md)             | AUT04   |
| [Grasshopper Execution Engine Architecture](GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md) | AUT05   |
| [Revit Execution Engine Architecture](REVIT_EXECUTION_ENGINE_ARCHITECTURE.md)             | AUT06   |
| [Qgis Execution Engine Architecture](QGIS_EXECUTION_ENGINE_ARCHITECTURE.md)               | AUT07   |
| [AutoCAD Execution Engine Architecture](AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md)         | AUT08   |
| [3ds Max Execution Engine Architecture](THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md)     | AUT09   |
| [Render Pipeline Engine Architecture](RENDER_PIPELINE_ENGINE_ARCHITECTURE.md)             | AUT10   |
| [Document Generation Engine Architecture](DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md)     | AUT11   |
| [Bim Coordination Engine Architecture](BIM_COORDINATION_ENGINE_ARCHITECTURE.md)           | AUT12   |
| [Validation Execution Engine Architecture](VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md)   | AUT13   |

---

## Memory Engines (MEM)

The **Project Memory Architecture** and memory engine siblings (MEM01–MEM10) define **how project information is organized, retrieved, and retained**. See [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) (MEM01).

| Document                                                                              | Purpose                        |
| ------------------------------------------------------------------------------------- | ------------------------------ |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                         | Cognitive memory umbrella — MA |
| [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md)                         | Hierarchy · graph — MEM01      |
| [Knowledge Memory Engine Architecture](KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)       | MEM02                          |
| [Client Memory Engine Architecture](CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)             | MEM03                          |
| [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)           | MEM04                          |
| [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)         | MEM05                          |
| [Version Graph Engine Architecture](VERSION_GRAPH_ENGINE_ARCHITECTURE.md)             | MEM06                          |
| [Embedding Engine Architecture](EMBEDDING_ENGINE_ARCHITECTURE.md)                     | MEM07                          |
| [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md)                     | MEM08                          |
| [Memory Optimization Engine Architecture](MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md) | MEM09                          |
| [Long-Term Memory Architecture](LONG_TERM_MEMORY_ARCHITECTURE.md)                     | MEM10                          |

---

## Future Shared Kernel

The shared kernel (`src/shared/`) provides cross-cutting domain primitives used by all bounded contexts. **Kernel runtime authority** is defined in [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) (KRN01). The Bible and ADRs govern remaining shared code.

| Package                  | Purpose                                             | Status      |
| ------------------------ | --------------------------------------------------- | ----------- |
| `shared/domain/`         | Branded types, errors, events base, `AggregateRoot` | Implemented |
| `shared/di/`             | Lightweight dependency injection container          | Implemented |
| `shared/infrastructure/` | Shared infrastructure (logging)                     | Partial     |

### Governance rules

| Rule                                                    | ADR / source                                            |
| ------------------------------------------------------- | ------------------------------------------------------- |
| No `shared/utils/`, `shared/common/`, `shared/helpers/` | [ADR-0024](../../adr/0024-remove-shared-utils.md)       |
| No `shared/contracts/` top-level layer                  | [ADR-0026](../../adr/0026-no-shared-contracts-layer.md) |
| Ports belong to bounded contexts                        | [ADR-0027](../../adr/0027-repository-port-placement.md) |

**Planned:** Dedicated Shared Kernel architecture document when bootstrap/config Implementação completes. See [GOVERNANCE.md](../GOVERNANCE.md) §10 approved structure.

---

## Repository Structure

How the codebase maps to architecture — folders, modules, and dependency boundaries.

| Document                                                                  | Purpose                                           |
| ------------------------------------------------------------------------- | ------------------------------------------------- |
| [C4 Level 4 — Code Organization](../c4/04-code-organization.md)           | Container → folder → module mapping               |
| [Software Architecture Bible — Ch. 20](../Software_Architecture_Bible.md) | Repository layout specification                   |
| [Architecture Report](../ARCHITECTURE_REPORT.md)                          | Documentation inventory and implementation status |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                    | Developer setup and project tree                  |

### Implemented module (Sprint 1.4)

```
src/atlas/project_brain/
├── domain/           # Aggregate, entities, value objects, events, services, ports
├── application/      # Commands, queries, use cases, DTOs
├── infrastructure/   # InMemoryProjectBrainRepository
└── api/              # FastAPI, composition root, OpenAPI
```

All other bounded contexts under `src/` retain layer scaffolds only.

---

## Sprint Documentation

Validation reports and gate documents tracking implementation progress.

| Sprint     | Document                                                                            | Status                                    | Scope                                                                                   |
| ---------- | ----------------------------------------------------------------------------------- | ----------------------------------------- | --------------------------------------------------------------------------------------- |
| **0**      | [Sprint 0 Validation](../SPRINT_0_VALIDATION.md)                                    | Complete                                  | Engineering foundation                                                                  |
| **1 gate** | [Implementation Readiness](../IMPLEMENTATION_READINESS_REPORT.md) (v4.0 reconciled) | Approved (historical) + reconciled status | Sprint 1 authorization; see [Final Report](../IMPLEMENTATION_READINESS_FINAL_REPORT.md) |
| **1.4**    | [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md)                                | Complete                                  | Project Brain four-layer stack                                                          |

### Architecture audit reports (historical)

| Document                                                                             | Purpose                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------ |
| [Shared Contracts Architecture Review](../SHARED_CONTRACTS_ARCHITECTURE_REVIEW.md)   | Pre-Sprint-1 audit — eliminate shared/contracts/ |
| [Developer Tooling Architecture Review](../DEVELOPER_TOOLING_ARCHITECTURE_REVIEW.md) | Pre-Sprint-1 tooling audit                       |
| [Shared Utils Migration Report](../SHARED_UTILS_MIGRATION_REPORT.md)                 | ADR-0024 migration record                        |

### Future sprint roadmap

Documented in [API Architecture — Future Evolution](API_ARCHITECTURE.md#future-evolution):

| Sprint | Capability                                  |
| ------ | ------------------------------------------- |
| 2      | Persistent repository (SQLite / PostgreSQL) |
| 3      | Domain event bus                            |
| 4      | Authentication / authorization              |
| 5      | Observability                               |
| 6      | Background jobs / async processing          |

---

## Architecture Governance

How architectural change is proposed, reviewed, accepted, and implemented.

| Document                         | Purpose                                                               |
| -------------------------------- | --------------------------------------------------------------------- |
| [Governance](../GOVERNANCE.md)   | RFC → Discussão → ADR → Implementação; authority hierarchy; ownership |
| [ADR Index](../../adr/README.md) | Decision registry and rules                                           |
| [PRD Index](../04_PRD/README.md) | Product requirements per bounded context                              |

### Quality gates

```bash
make ci          # lint + typecheck + 142 tests + import-linter
```

### Sprint gates

| Gate                | Document                                                                                                                                                      |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sprint 0 complete   | [SPRINT_0_VALIDATION.md](../SPRINT_0_VALIDATION.md)                                                                                                           |
| Sprint 1.4 complete | [SPRINT_1.4_VALIDATION.md](../SPRINT_1.4_VALIDATION.md)                                                                                                       |
| Layer documentation | This index                                                                                                                                                    |
| All four layers     | [API](API_ARCHITECTURE.md) · [Application](APPLICATION_ARCHITECTURE.md) · [Domain](DOMAIN_ARCHITECTURE.md) · [Infrastructure](INFRASTRUCTURE_ARCHITECTURE.md) |

**Frozen boundary:** Architecture v1.0 (Bible). Changes to frozen boundaries require CTO approval and an ADR.

---

## Product Requirements

Bounded context behavior specifications — constrained by Constitution and Bible.

| Document                                                    | Purpose                              |
| ----------------------------------------------------------- | ------------------------------------ |
| [PRD Index](../04_PRD/README.md)                            | All product requirement documents    |
| [PRD-001 Project Brain](../04_PRD/PRD_001_Project_Brain.md) | Primary driver for implemented stack |

---

## Recommended reading paths

### New architect — full orientation

1. [Constitution](../00_Constitution.md)
2. [Software Architecture Bible](../Software_Architecture_Bible.md) — Ch. 8, 19, 20, 21
3. [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) — unified AI system layers
4. [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) — semantic memory model
5. [Memory Architecture](MEMORY_ARCHITECTURE.md) — cognitive memory types and lifecycle
6. [Reasoning Architecture](REASONING_ARCHITECTURE.md) — justified decisions and confidence
7. [Multi-Agent Orchestration Architecture](MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) — agent collaboration and consensus
8. [PE AI Studio Operating System](PE_AI_STUDIO_OPERATING_SYSTEM.md) — cognitive OS, sessions, and runtime governance
9. [C4 Model](../c4/README.md) — all four levels
10. Layer docs in order: [Domain](DOMAIN_ARCHITECTURE.md) → [Application](APPLICATION_ARCHITECTURE.md) → [Infrastructure](INFRASTRUCTURE_ARCHITECTURE.md) → [API](API_ARCHITECTURE.md)
11. [Sprint 1.4 Validation](../SPRINT_1.4_VALIDATION.md)

### Implementing a new endpoint

1. [API Architecture](API_ARCHITECTURE.md) — Non-goals, DTO isolation, thin controllers
2. [Application Architecture](APPLICATION_ARCHITECTURE.md) — use case pattern
3. [ADR-0025](../../adr/0025-presentation-layer.md) — Presentation Layer rules

### Proposing an architectural change

1. [Governance](../GOVERNANCE.md) — RFC → ADR process
2. [ADR Index](../../adr/README.md) — check for existing decisions
3. Draft ADR before any implementation

### Sprint 2 — persistence

1. [Infrastructure Architecture](INFRASTRUCTURE_ARCHITECTURE.md) — adapter pattern
2. [API Architecture — Sprint 2](API_ARCHITECTURE.md#sprint-2--persistent-repository)
3. [Application Architecture — Ports](APPLICATION_ARCHITECTURE.md#ports)

---

## Document History

| Version | Date       | Changes                                                                                |
| ------- | ---------- | -------------------------------------------------------------------------------------- |
| 1.0     | 2026-07-22 | Initial index (Presentation only)                                                      |
| 1.1     | 2026-07-22 | Added Domain, Application, Infrastructure layer docs                                   |
| 2.0     | 2026-07-22 | Official architect landing page — full navigation                                      |
| 2.1     | 2026-07-22 | Governance v2.0 cross-links                                                            |
| 2.2     | 2026-07-22 | Documentation Freshness Phase 1 — metadata + docs-check                                |
| 2.3     | 2026-07-23 | Cognitive Architecture — CA-PEAI-2026 system authority                                 |
| 2.4     | 2026-07-23 | Knowledge Graph Architecture — KGA-PEAI-2026 semantic authority                        |
| 2.5     | 2026-07-23 | Memory Architecture — MA-PEAI-2026 cognitive memory authority                          |
| 2.6     | 2026-07-23 | Reasoning Architecture — RA-PEAI-2026 cognitive reasoning authority                    |
| 2.7     | 2026-07-23 | Multi-Agent Orchestration Architecture — MAOA-PEAI-2026                                |
| 2.8     | 2026-07-23 | PE AI Studio Operating System — PAOS-PEAI-2026                                         |
| 2.9     | 2026-07-23 | Development Architecture section — DEV01-PEAI-2026 link                                |
| 2.10    | 2026-07-23 | Core SDK Architecture — DEV02-PEAI-2026 link                                           |
| 2.11    | 2026-07-23 | Runtime Architecture — DEV03-PEAI-2026 link                                            |
| 2.12    | 2026-07-23 | Rhino Plugin Architecture — DEV04-PEAI-2026 link                                       |
| 2.13    | 2026-07-23 | Rhino Observer Architecture — DEV05-PEAI-2026 link                                     |
| 2.14    | 2026-07-23 | Rhino Command Engine Architecture — DEV06-PEAI-2026 link                               |
| 2.15    | 2026-07-23 | Rhino Context Synchronization Architecture — DEV07-PEAI-2026 link                      |
| 2.16    | 2026-07-23 | Grasshopper Platform Architecture — DEV08-PEAI-2026 link                               |
| 2.17    | 2026-07-23 | Grasshopper Definition Model — DEV09-PEAI-2026 link                                    |
| 2.18    | 2026-07-23 | Parametric Semantic Graph Architecture — DEV10-PEAI-2026 link                          |
| 2.19    | 2026-07-23 | Grasshopper Definition Lifecycle Architecture — DEV11-PEAI-2026 link                   |
| 2.20    | 2026-07-23 | Grasshopper Execution Model Architecture — DEV12-PEAI-2026 link                        |
| 2.21    | 2026-07-23 | Parametric Component Model Architecture — DEV13-PEAI-2026 link                         |
| 2.22    | 2026-07-23 | Grasshopper Observer Architecture — DEV14-PEAI-2026 link                               |
| 2.23    | 2026-07-23 | Grasshopper Context Synchronization Architecture — DEV15-PEAI-2026 link                |
| 2.24    | 2026-07-23 | Grasshopper Command Engine Architecture — DEV16-PEAI-2026 link                         |
| 2.36    | 2026-07-23 | Conversation Architecture — DEV28-PEAI-2026 link                                       |
| 2.37    | 2026-07-23 | Human Interaction Architecture — DEV29-PEAI-2026 link                                  |
| 2.38    | 2026-07-23 | Architecture Baseline & Governance — DEV30-PEAI-2026 link                              |
| 2.65    | 2026-07-23 | Human Interaction Engine Implementation Architecture — IMP13-PEAI-2026 link            |
| 2.64    | 2026-07-23 | Conversation Engine Implementation Architecture — IMP12-PEAI-2026 link                 |
| 2.63    | 2026-07-23 | Session Engine Implementation Architecture — IMP11-PEAI-2026 link                      |
| 2.62    | 2026-07-23 | Tool Invocation Engine Implementation Architecture — IMP10-PEAI-2026 link              |
| 2.61    | 2026-07-23 | Agent Coordination Engine Implementation Architecture — IMP09-PEAI-2026 link           |
| 2.60    | 2026-07-23 | Task Execution Engine Implementation Architecture — IMP08-PEAI-2026 link               |
| 2.59    | 2026-07-23 | Planning Engine Implementation Architecture — IMP07-PEAI-2026 link                     |
| 2.58    | 2026-07-23 | Workflow Engine Implementation Architecture — IMP06-PEAI-2026 link                     |
| 2.57    | 2026-07-23 | Intent Engine Implementation Architecture — IMP05-PEAI-2026 link                       |
| 2.56    | 2026-07-23 | Knowledge Engine Implementation Architecture — IMP04-PEAI-2026 link                    |
| 2.55    | 2026-07-23 | Memory Engine Implementation Architecture — IMP03-PEAI-2026 link                       |
| 2.54    | 2026-07-23 | Runtime Implementation Architecture — IMP02-PEAI-2026 link                             |
| 2.53    | 2026-07-23 | Core SDK Implementation Architecture — IMP01-PEAI-2026 link                            |
| 2.70    | 2026-07-23 | MEM01–MEM10 Memory Engine Architecture — POST-IT 10 · 11 · 12 links                    |
| 2.69    | 2026-07-23 | KRN01–KRN10 Kernel Architecture — POST-IT 02 · 03 · 11 · 12 links                      |
| 2.68    | 2026-07-23 | DEC02–DEC06 Decision Engine Architecture + DEC07 CRT · DEC08 AIL renumber              |
| 2.67    | 2026-07-23 | DES01–DES03 · DES06 Design Intelligence Architecture — POST-IT 04 · 05 · 11 · 12 links |
| 2.66    | 2026-07-23 | INT02–INT05 Intelligence Architecture — POST-IT 06–09 links                            |
| 2.62    | 2026-07-23 | Architecture Intelligence Architecture — INT01-PEAI-2026 link                          |
| 2.61    | 2026-07-23 | Architectural Intent Language Architecture — DEC03-PEAI-2026 link                      |
| 2.60    | 2026-07-23 | Capability Routing Architecture — DEC02-PEAI-2026 link                                 |
| 2.59    | 2026-07-23 | Decision Intelligence Architecture — DEC01-PEAI-2026 link                              |
| 2.58    | 2026-07-23 | Software Orchestrator Architecture — AUT15-PEAI-2026 link                              |
| 2.57    | 2026-07-23 | OpenAI Cognitive Runtime Architecture — AUT14-PEAI-2026 link                           |
| 2.56    | 2026-07-23 | Grasshopper Autonomous Agent Architecture — AUT03-PEAI-2026 link                       |
| 2.55    | 2026-07-23 | Rhino Autonomous Agent Architecture — AUT02-PEAI-2026 link                             |
| 2.54    | 2026-07-23 | Autonomous Execution Architecture — AUT01-PEAI-2026 link                               |
| 2.53    | 2026-07-23 | Briefing Intelligence Architecture — DOC01-PEAI-2026 link                              |
| 2.52    | 2026-07-23 | Developer Experience Architecture — ENG12-PEAI-2026 link                               |
| 2.50    | 2026-07-23 | Observability Architecture — ENG10-PEAI-2026 link                                      |
| 2.49    | 2026-07-23 | Security Architecture — ENG09-PEAI-2026 link                                           |
| 2.48    | 2026-07-23 | Release Engineering Architecture — ENG08-PEAI-2026 link                                |
| 2.47    | 2026-07-23 | Testing Architecture — ENG07-PEAI-2026 link                                            |
| 2.46    | 2026-07-23 | Quality Assurance Architecture — ENG06-PEAI-2026 link                                  |
| 2.45    | 2026-07-23 | Dependency Architecture — ENG05-PEAI-2026 link                                         |
| 2.44    | 2026-07-23 | Build & Workspace Architecture — ENG04-PEAI-2026 link                                  |
| 2.43    | 2026-07-23 | Package Architecture — ENG03-PEAI-2026 link                                            |
| 2.42    | 2026-07-23 | Repository Architecture — ENG13-PEAI-2026 link                                         |
| 2.41    | 2026-07-23 | Engineering Governance Architecture — ENG01-PEAI-2026 link                             |
| 2.40    | 2026-07-23 | Architecture Conformance Report — AR01-CR-2026 Certified                               |
| 2.39    | 2026-07-23 | Architecture Release 1.0 — AR01-PEAI-2026 link                                         |
