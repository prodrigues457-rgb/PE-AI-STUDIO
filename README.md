# PE AI Studio

Knowledge-first AI platform for architecture.

## Vision

- Read briefs, manuals and brandbooks before generating geometry.
- Preserve architect authorship.
- Rhino + Grasshopper are execution engines.

## Current Status (Implementation Phase — ED-001)

**Executive Directive 001 issued 2026-07-23** — Architecture & Governance phases **closed**. Implementation **authorized**.

Baseline **v1.1.0** (Sprint 2). **Next:** Sprint Execução 1 = MEP Sprint 3 — Core Event Framework.

Project Brain is **fully implemented** across four Clean Architecture layers with **durable persistence**:

- **Domain** — aggregate, entities, value objects, events, domain services
- **Application** — 8 use cases, commands, queries, DTOs
- **Infrastructure** — InMemory, SQLite, and PostgreSQL repository adapters; Alembic migrations
- **Presentation** — FastAPI REST API with OpenAPI; env-driven composition root

**173 tests** (172 passing, 1 skipped) via `make ci`.

## Quick Start

See [DEVELOPMENT.md](DEVELOPMENT.md) for setup, commands, and API endpoints.

## Architecture Documentation

**Start here:** [Architecture Index](docs/architecture/README.md) — official landing page for architects.

| Document                                                                                                                                  | Purpose                                                                          |
| ----------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| [Architecture Index](docs/architecture/README.md)                                                                                         | Full navigation — Bible, C4, ADRs, layers, governance                            |
| [Constitution](docs/00_Constitution.md)                                                                                                   | Inviolable principles                                                            |
| [**Executive Directive 001**](docs/directives/EXECUTIVE_DIRECTIVE_001.md)                                                                 | **CTO Decision — Implementation phase authorized**                               |
| [**Engineering Golden Rules**](docs/ENGINEERING_GOLDEN_RULES.md)                                                                          | **Charter of Principles** — manifesto, 10 rules, oath                            |
| [**Engineering OS**](docs/ENGINEERING_OS.md)                                                                                              | **Constituição da Engenharia** — valores, processos, RACI, SLAs                  |
| [Software Architecture Bible](docs/Software_Architecture_Bible.md)                                                                        | Architecture v1.0 specification                                                  |
| [Layer docs](docs/architecture/README.md#layer-architecture)                                                                              | Domain · Application · Infrastructure · API                                      |
| [C4 Model](docs/c4/README.md)                                                                                                             | Structural views (4 levels)                                                      |
| [ADRs](adr/README.md)                                                                                                                     | Architecture Decision Records                                                    |
| [Sprint 2 Validation](docs/SPRINT_2_VALIDATION.md)                                                                                        | Current implementation status                                                    |
| [Sprint 1.4 Validation](docs/SPRINT_1.4_VALIDATION.md)                                                                                    | Previous sprint baseline                                                         |
| [Repository Release Guide](REPOSITORY_RELEASE_GUIDE.md)                                                                                   | GitFlow and SemVer release process                                               |
| [**Master Engineering Program**](docs/MASTER_PROGRAM.md)                                                                                  | **Official execution program** — v1.2→v2.0, KPIs, scorecard                      |
| [**Engineering Manual**](docs/ENGINEERING_MANUAL.md)                                                                                      | **Manual operacional** — Git, DoR/DoD, CI/CD, checklists                         |
| [**Monorepo Architecture**](docs/development/MONOREPO_ARCHITECTURE.md)                                                                    | **Code organization** — apps, packages, SDK, boundaries (DEV01)                  |
| [**Core SDK Architecture**](docs/development/CORE_SDK_ARCHITECTURE.md)                                                                    | **Core SDK** — cognitive nucleus, services, contracts (DEV02)                    |
| [**Runtime Architecture**](docs/development/RUNTIME_ARCHITECTURE.md)                                                                      | **Runtime** — execution host, lifecycle, plugins (DEV03)                         |
| [**Rhino Plugin Architecture**](docs/development/RHINO_PLUGIN_ARCHITECTURE.md)                                                            | **Rhino plugin** — native UI, thin client (DEV04)                                |
| [**Rhino Observer Architecture**](docs/development/RHINO_OBSERVER_ARCHITECTURE.md)                                                        | **Rhino Observer** — sensory layer (DEV05)                                       |
| [**Rhino Command Engine Architecture**](docs/development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                            | **Rhino Command Engine** — motor layer (DEV06)                                   |
| [**Context Synchronization Architecture**](docs/development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)                                | **Context Synchronization** — CAD ↔ cognition (DEV07)                            |
| [**Grasshopper Platform Architecture**](docs/development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                            | **Grasshopper Platform** — parametric integration (DEV08)                        |
| [**Grasshopper Definition Model**](docs/development/GRASSHOPPER_DEFINITION_MODEL.md)                                                      | **Definition Model** — canonical graph schema (DEV09)                            |
| [**Parametric Semantic Graph**](docs/development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                                               | **PSG** — semantic parametric layer (DEV10)                                      |
| [**Definition Lifecycle**](docs/development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)                                             | **Definition Lifecycle** — state machine (DEV11)                                 |
| [**Execution Model**](docs/development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                                                       | **Execution Model** — graph resolution (DEV12)                                   |
| [**Parametric Component Model**](docs/development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                                             | **PCM** — canonical components (DEV13)                                           |
| [**Grasshopper Observer**](docs/development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                                                         | **Observer** — parametric sensory layer (DEV14)                                  |
| [**Grasshopper Context Sync**](docs/development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)                                      | **Context Sync** — parametric context bridge (DEV15)                             |
| [**Grasshopper Command Engine**](docs/development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                                             | **Command Engine** — parametric motor layer (DEV16)                              |
| [**Grasshopper Generation Engine**](docs/development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)                                       | **Generation Engine** — GDM · PCM · PSG synthesis (DEV17)                        |
| [**Grasshopper Analysis Engine**](docs/development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                                           | **Analysis Engine** — GDM · PSG evaluation (DEV18)                               |
| [**Grasshopper Debug Engine**](docs/development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                                                 | **Debug Engine** — parametric diagnosis (DEV19)                                  |
| [**Intent Orchestration**](docs/development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                                                         | **Intent Orchestration** — user → Execution Plan (DEV20)                         |
| [**Session Architecture**](docs/development/SESSION_ARCHITECTURE.md)                                                                      | **Session** — lifecycle · continuity (DEV27)                                     |
| [**Conversation Architecture**](docs/development/CONVERSATION_ARCHITECTURE.md)                                                            | **Conversation** — dialogue · messages (DEV28)                                   |
| [**Human Interaction Architecture**](docs/development/HUMAN_INTERACTION_ARCHITECTURE.md)                                                  | **Human Interaction** — input/output · channels (DEV29)                          |
| [**Architecture Baseline & Governance**](docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                            | **Architecture Baseline** — contracts · conformance (DEV30)                      |
| [**Architecture Release 1.0**](releases/v1.0/ARCHITECTURE_RELEASE.md)                                                                     | **Official Release** — stable architecture (AR01)                                |
| [**Architecture Inventory**](releases/v1.0/ARCHITECTURE_INVENTORY.md)                                                                     | **Inventory** — complete architecture catalog                                    |
| [**Conformance Report**](releases/v1.0/CONFORMANCE_REPORT.md)                                                                             | **Baseline audit** — Architecture Release 1.0 Certified                          |
| [**Engineering Governance Architecture**](docs/engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                        | **Engineering authority** — implementation governance (ENG01)                    |
| [**Engineering Blueprint**](docs/engineering/ENGINEERING_BLUEPRINT.md)                                                                    | **Engineering blueprint** — engineering foundation (ENG02)                       |
| [**Repository Architecture**](docs/engineering/REPOSITORY_ARCHITECTURE.md)                                                                | **Repository authority** — monorepo structure (ENG13)                            |
| [**Package Architecture**](docs/engineering/PACKAGE_ARCHITECTURE.md)                                                                      | **Package registry** — all platform packages (ENG03)                             |
| [**Build & Workspace Architecture**](docs/engineering/BUILD_WORKSPACE_ARCHITECTURE.md)                                                    | **Build system** — pnpm · Turbo · CI/Release (ENG04)                             |
| [**Dependency Architecture**](docs/engineering/DEPENDENCY_ARCHITECTURE.md)                                                                | **Dependency graph** — imports · validation (ENG05)                              |
| [**Quality Assurance Architecture**](docs/engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                  | **Quality gates** — CI validation · reports (ENG06)                              |
| [**Testing Architecture**](docs/engineering/TESTING_ARCHITECTURE.md)                                                                      | **Test taxonomy** — types · matrix · layout (ENG07)                              |
| [**Release Engineering Architecture**](docs/engineering/RELEASE_ENGINEERING_ARCHITECTURE.md)                                              | **Release lifecycle** — semver · pipelines · rollback (ENG08)                    |
| [**Security Architecture**](docs/engineering/SECURITY_ARCHITECTURE.md)                                                                    | **Security controls** — supply chain · SBOM · gates (ENG09)                      |
| [**Observability Architecture**](docs/engineering/OBSERVABILITY_ARCHITECTURE.md)                                                          | **Observability** — logs · metrics · tracing · alerts (ENG10)                    |
| [**Performance Engineering Architecture**](docs/engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                      | **Performance** — budgets · profiling · benchmarks (ENG11)                       |
| [**Developer Experience Architecture**](docs/engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                            | **Developer Experience** — onboarding · CLI · templates · IDE (ENG12)            |
| [**Core SDK Implementation Architecture**](docs/implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | **Core SDK Implementation** — DI · lifecycle · plugins (IMP01)                   |
| [**Runtime Implementation Architecture**](docs/implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | **Runtime Implementation** — host · bootstrap · health (IMP02)                   |
| [**Memory Engine Implementation Architecture**](docs/implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | **Memory Engine Implementation** — store · index · snapshots (IMP03)             |
| [**Knowledge Engine Implementation Architecture**](docs/implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | **Knowledge Engine Implementation** — graph · query · inference (IMP04)          |
| [**Intent Engine Implementation Architecture**](docs/implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | **Intent Engine Implementation** — parse · classify · resolve (IMP05)            |
| [**Workflow Engine Implementation Architecture**](docs/implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | **Workflow Engine Implementation** — compose · templates · validate (IMP06)      |
| [**Planning Engine Implementation Architecture**](docs/implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | **Planning Engine Implementation** — plan · dependencies · optimize (IMP07)      |
| [**Task Execution Engine Implementation Architecture**](docs/implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | **Task Execution Engine Implementation** — schedule · queue · recovery (IMP08)   |
| [**Agent Coordination Engine Implementation Architecture**](docs/implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | **Agent Coordination Engine Implementation** — assign · sync · health (IMP09)    |
| [**Tool Invocation Engine Implementation Architecture**](docs/implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | **Tool Invocation Engine Implementation** — registry · invoke · sandbox (IMP10)  |
| [**Session Engine Implementation Architecture**](docs/implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | **Session Engine Implementation** — lifecycle · context · recovery (IMP11)       |
| [**Conversation Engine Implementation Architecture**](docs/implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | **Conversation Engine Implementation** — messages · turns · history (IMP12)      |
| [**Human Interaction Engine Implementation Architecture**](docs/implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | **Human Interaction Engine Implementation** — channels · input · output (IMP13)  |
| [**Briefing Intelligence Architecture**](docs/architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                         | **Briefing Intelligence** — comprehension · inference · strategy (DOC01)         |
| [**Autonomous Execution Architecture**](docs/architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                           | **Autonomous Execution** — digital architect · states · rollback · audit (AUT01) |
| [**Rhino Autonomous Agent Architecture**](docs/architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                       | **Rhino Autonomous Agent** — AUT-RH · modeling · validation (AUT02)              |
| [**Grasshopper Autonomous Agent Architecture**](docs/architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                           | **Grasshopper Autonomous Agent** — AUT-GH · graph · repair (AUT03)               |
| [**Rhino Execution Engine Architecture**](docs/architecture/RHINO_EXECUTION_ENGINE_ARCHITECTURE.md)                                       | **Rhino Execution Engine** — modeling · commands · validation (AUT04)            |
| [**Grasshopper Execution Engine Architecture**](docs/architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md)                           | **Grasshopper Execution Engine** — definitions · compute · repair (AUT05)        |
| [**Revit Execution Engine Architecture**](docs/architecture/REVIT_EXECUTION_ENGINE_ARCHITECTURE.md)                                       | **Revit Execution Engine** — BIM execution · coordination (AUT06)                |
| [**QGIS Execution Engine Architecture**](docs/architecture/QGIS_EXECUTION_ENGINE_ARCHITECTURE.md)                                         | **QGIS Execution Engine** — geospatial analysis · layers (AUT07)                 |
| [**AutoCAD Execution Engine Architecture**](docs/architecture/AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md)                                   | **AutoCAD Execution Engine** — CAD drafting · exports (AUT08)                    |
| [**3ds Max Execution Engine Architecture**](docs/architecture/THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md)                               | **3ds Max Execution Engine** — visualization · scene execution (AUT09)           |
| [**Render Pipeline Engine Architecture**](docs/architecture/RENDER_PIPELINE_ENGINE_ARCHITECTURE.md)                                       | **Render Pipeline Engine** — render orchestration (AUT10)                        |
| [**Document Generation Engine Architecture**](docs/architecture/DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md)                               | **Document Generation Engine** — document production (AUT11)                     |
| [**BIM Coordination Engine Architecture**](docs/architecture/BIM_COORDINATION_ENGINE_ARCHITECTURE.md)                                     | **BIM Coordination Engine** — model coordination (AUT12)                         |
| [**Validation Execution Engine Architecture**](docs/architecture/VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md)                             | **Validation Execution Engine** — rule validation (AUT13)                        |
| [**OpenAI Cognitive Runtime Architecture**](docs/architecture/OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                   | **OpenAI Cognitive Runtime** — Responses API · inference (AUT14)                 |
| [**Software Orchestrator Architecture**](docs/architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                         | **Software Orchestrator** — multi-software pipeline (AUT15)                      |
| [**Decision Intelligence Architecture**](docs/architecture/DECISION_INTELLIGENCE_ARCHITECTURE.md)                                         | **Decision Intelligence** — criteria · MCDA · commitment (DEC01)                 |
| [**Architectural Decision Engine Architecture**](docs/architecture/ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)                         | **Architectural Decision Engine** — POST-IT 03 · 05 · 12 (DEC02)                 |
| [**Multi-Criteria Evaluation Engine Architecture**](docs/architecture/MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md)                   | **Multi-Criteria Evaluation** — AHP · Pareto (DEC03)                             |
| [**Architectural Constraint Engine Architecture**](docs/architecture/ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)                     | **Constraint Engine** — conflicts · resolution (DEC04)                           |
| [**Optimization Engine Architecture**](docs/architecture/OPTIMIZATION_ENGINE_ARCHITECTURE.md)                                             | **Optimization Engine** — GA · NSGA-II (DEC05)                                   |
| [**Explainability Engine Architecture**](docs/architecture/EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                                         | **Explainability Engine** — reason chain · audit (DEC06)                         |
| [**Capability Routing Architecture**](docs/architecture/CAPABILITY_ROUTING_ARCHITECTURE.md)                                               | **Capability Routing** — registry · matching · pipeline (DEC07)                  |
| [**Architectural Intent Language Architecture**](docs/architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                         | **Architectural Intent Language (AIL)** — platform-neutral contract (DEC08)      |
| [**Architecture Intelligence Architecture**](docs/architecture/ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                                 | **Architecture Intelligence** — POST-IT 05 (INT01)                               |
| [**Terrain Intelligence Architecture**](docs/architecture/TERRAIN_INTELLIGENCE_ARCHITECTURE.md)                                           | **Terrain Intelligence** — POST-IT 06 (INT02)                                    |
| [**Solar Intelligence Architecture**](docs/architecture/SOLAR_INTELLIGENCE_ARCHITECTURE.md)                                               | **Solar Intelligence** — POST-IT 07 (INT03)                                      |
| [**Climate Intelligence Architecture**](docs/architecture/CLIMATE_INTELLIGENCE_ARCHITECTURE.md)                                           | **Climate Intelligence** — POST-IT 08 (INT04)                                    |
| [**Regulatory Intelligence Architecture**](docs/architecture/REGULATORY_INTELLIGENCE_ARCHITECTURE.md)                                     | **Regulatory Intelligence** — POST-IT 09 (INT05)                                 |
| [**Architectural Design Intelligence Architecture**](docs/architecture/ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md)                 | **Architectural Design Process** — POST-IT 05 · 12 (DES01)                       |
| [**Computational Design Intelligence Architecture**](docs/architecture/COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md)                 | **Computational Design** — POST-IT 04 · 11 (DES02)                               |
| [**Site Planning Intelligence Architecture**](docs/architecture/SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)                               | **Site Planning** — INT02–05 (DES03)                                             |
| [**Architectural Style Intelligence Architecture**](docs/architecture/ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md)                   | **Architectural Style Principles** (DES06)                                       |
| [**PE AI Core Runtime Architecture**](docs/architecture/PE_AI_CORE_RUNTIME_ARCHITECTURE.md)                                               | **Core Runtime Kernel** — POST-IT 02 · 03 · 11 · 12 (KRN01)                      |
| [**Agent Orchestrator Kernel Architecture**](docs/architecture/AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md)                                 | **Agent Orchestrator** (KRN02)                                                   |
| [**Workflow Kernel Architecture**](docs/architecture/WORKFLOW_KERNEL_ARCHITECTURE.md)                                                     | **Workflow Engine Kernel** (KRN03)                                               |
| [**Execution Graph Kernel Architecture**](docs/architecture/EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md)                                       | **Execution Graph Engine** (KRN04)                                               |
| [**State Machine Kernel Architecture**](docs/architecture/STATE_MACHINE_KERNEL_ARCHITECTURE.md)                                           | **State Machine Engine** (KRN05)                                                 |
| [**Task Scheduler Kernel Architecture**](docs/architecture/TASK_SCHEDULER_KERNEL_ARCHITECTURE.md)                                         | **Task Scheduler** (KRN06)                                                       |
| [**Dependency Resolver Kernel Architecture**](docs/architecture/DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md)                               | **Dependency Resolver** (KRN07)                                                  |
| [**Context Kernel Architecture**](docs/architecture/CONTEXT_KERNEL_ARCHITECTURE.md)                                                       | **Context Engine Kernel** (KRN08)                                                |
| [**Capability Registry Kernel Architecture**](docs/architecture/CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md)                               | **Capability Registry** (KRN09)                                                  |
| [**Plugin Manager Kernel Architecture**](docs/architecture/PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md)                                         | **Plugin Manager** (KRN10)                                                       |
| [**Project Memory Architecture**](docs/architecture/PROJECT_MEMORY_ARCHITECTURE.md)                                                       | **Project Memory** — POST-IT 10 · 11 · 12 (MEM01)                                |
| [**Knowledge Memory Engine Architecture**](docs/architecture/KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)                                     | **Knowledge Memory** (MEM02)                                                     |
| [**Client Memory Engine Architecture**](docs/architecture/CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)                                           | **Client Memory** (MEM03)                                                        |
| [**Design History Engine Architecture**](docs/architecture/DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)                                         | **Design History** (MEM04)                                                       |
| [**Semantic Search Engine Architecture**](docs/architecture/SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)                                       | **Semantic Search** (MEM05)                                                      |
| [**Version Graph Engine Architecture**](docs/architecture/VERSION_GRAPH_ENGINE_ARCHITECTURE.md)                                           | **Version Graph** (MEM06)                                                        |
| [**Embedding Engine Architecture**](docs/architecture/EMBEDDING_ENGINE_ARCHITECTURE.md)                                                   | **Embedding Engine** (MEM07)                                                     |
| [**Retrieval Engine Architecture**](docs/architecture/RETRIEVAL_ENGINE_ARCHITECTURE.md)                                                   | **Retrieval Engine** (MEM08)                                                     |
| [**Memory Optimization Engine Architecture**](docs/architecture/MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md)                               | **Memory Optimization** (MEM09)                                                  |
| [**Long-Term Memory Architecture**](docs/architecture/LONG_TERM_MEMORY_ARCHITECTURE.md)                                                   | **Long-Term Memory** (MEM10)                                                     |
| [**Workflow Architecture**](docs/development/WORKFLOW_ARCHITECTURE.md)                                                                    | **Workflow** — process orchestration (DEV26)                                     |
| [**Planning Architecture**](docs/development/PLANNING_ARCHITECTURE.md)                                                                    | **Planning** — Execution Plan → Execution Graph (DEV21)                          |
| [**Agent Coordination Architecture**](docs/development/AGENT_COORDINATION_ARCHITECTURE.md)                                                | **Agent Coordination** — task → agent (DEV23)                                    |
| [**Task Execution Architecture**](docs/development/TASK_EXECUTION_ARCHITECTURE.md)                                                        | **Task Execution** — graph → operations (DEV22)                                  |
| [**Tool Invocation Architecture**](docs/development/TOOL_INVOCATION_ARCHITECTURE.md)                                                      | **Tool Invocation** — capability → tool (DEV24)                                  |
| [**Multi-Agent Collaboration Architecture**](docs/development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                                  | **Multi-Agent Collaboration** — protocols · consensus (DEV25)                    |
| [Code Review Process](docs/governance/CODE_REVIEW_PROCESS.md)                                                                             | Mandatory PR audit process                                                       |
| [Testing Strategy](docs/testing/TESTING_STRATEGY.md)                                                                                      | 18 test types, pipeline, coverage                                                |
| [Governance](docs/GOVERNANCE.md)                                                                                                          | RFC → ADR → Implementação process                                                |
| [EDR Standard](docs/governance/EDR_STANDARD.md)                                                                                           | Engineering Decision Records — ADR ≠ EDR                                         |
| [EDR Registry](edr/README.md)                                                                                                             | 10 reference EDRs (OpenTelemetry, pgvector, Redis, …)                            |
| [Rhino & Grasshopper Copilot Framework](docs/ai/RHINO_GRASSHOPPER_COPILOT_FRAMEWORK.md)                                                   | **Product identity** — native Rhino/GH copilot philosophy                        |
| [AI Cognitive Architecture](docs/ai/AI_COGNITIVE_ARCHITECTURE.md)                                                                         | **How AI thinks** — cognitive pipeline (conceptual)                              |
| [Cognitive Architecture](docs/architecture/COGNITIVE_ARCHITECTURE.md)                                                                     | **Integrated cognitive system** — six layers, collaboration, Cognitive Graph     |
| [Knowledge Graph Architecture](docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)                                                         | **Semantic knowledge architecture** — USG, specialized graphs, ontologies        |
| [Memory Architecture](docs/architecture/MEMORY_ARCHITECTURE.md)                                                                           | **Cognitive memory architecture** — types, lifecycle, consolidation, forgetting  |
| [Reasoning Architecture](docs/architecture/REASONING_ARCHITECTURE.md)                                                                     | **Cognitive reasoning architecture** — hypotheses, evidence, confidence L0–L5    |
| [Multi-Agent Orchestration Architecture](docs/architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md)                                     | **Multi-agent collaboration** — agents, consensus, modes A–F                     |
| [PE AI Studio Operating System](docs/architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                                                       | **Cognitive operating system** — managers, sessions, states, Operating Graph     |
| [Context Engine](docs/ai/CONTEXT_ENGINE.md)                                                                                               | **Context motor** — PCM, SCU, versioning (official)                              |
| [Knowledge Graph](docs/ai/KNOWLEDGE_GRAPH.md)                                                                                             | **Knowledge memory** — nodes, edges, claims (official)                           |
| [Design Intelligence Engine](docs/ai/DESIGN_INTELLIGENCE_ENGINE.md)                                                                       | **Design reasoning** — layout, approval before geometry                          |
| [Computational Design Intelligence Engine](docs/ai/COMPUTATIONAL_DESIGN_INTELLIGENCE_ENGINE.md)                                           | **Computational design** — parametric systems, morphogenesis                     |
| [Rhino Intelligence Engine](docs/ai/RHINO_INTELLIGENCE_ENGINE.md)                                                                         | **Rhino intelligence** — objects, layers, model evolution                        |
| [Grasshopper Intelligence Engine](docs/ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                                                             | **Grasshopper intelligence** — definitions, clusters, modules                    |
| [Engineering Intelligence Engine](docs/ai/ENGINEERING_INTELLIGENCE_ENGINE.md)                                                             | **Engineering intelligence** — fabrication, CNC, construction docs               |
| [Regulatory Intelligence Engine](docs/ai/REGULATORY_INTELLIGENCE_ENGINE.md)                                                               | **Regulatory intelligence** — norms, compliance, approval packages               |
| [Domain Intelligence Architecture](docs/ai/DOMAIN_INTELLIGENCE_ARCHITECTURE.md)                                                           | **Domain specialization** — 17 practice domains, cross-domain                    |
| [Design Language Intelligence Engine](docs/ai/DESIGN_LANGUAGE_INTELLIGENCE_ENGINE.md)                                                     | **Design language** — DNA, principles, originality protection                    |
| [Design Philosophy Intelligence Engine](docs/ai/DESIGN_PHILOSOPHY_INTELLIGENCE_ENGINE.md)                                                 | **Design philosophy** — schools, theory, universal principles                    |
| [Material Intelligence Engine](docs/ai/MATERIAL_INTELLIGENCE_ENGINE.md)                                                                   | **Material intelligence** — material science, properties, compatibility          |
| [Lighting Intelligence Engine](docs/ai/LIGHTING_INTELLIGENCE_ENGINE.md)                                                                   | **Lighting intelligence** — natural/artificial light, comfort, rendering         |
| [Acoustics Intelligence Engine](docs/ai/ACOUSTICS_INTELLIGENCE_ENGINE.md)                                                                 | **Acoustics intelligence** — sound, reverberation, soundscape                    |
| [Human Experience Intelligence Engine](docs/ai/HUMAN_EXPERIENCE_INTELLIGENCE_ENGINE.md)                                                   | **Human experience** — perception, emotion, wellbeing, inclusion                 |
| [Simulation Intelligence Engine](docs/ai/SIMULATION_INTELLIGENCE_ENGINE.md)                                                               | **Simulation intelligence** — coordination, interpretation, optimization         |
| [Digital Twin Intelligence Engine](docs/ai/DIGITAL_TWIN_INTELLIGENCE_ENGINE.md)                                                           | **Digital twin** — living asset T0–T4, Asset KG, operational memory              |
| [Creativity & Innovation Intelligence Engine](docs/ai/CREATIVITY_INNOVATION_INTELLIGENCE_ENGINE.md)                                       | **Creativity & innovation** — concepts, Idea Graph, exploration                  |
| [Communication Intelligence Engine](docs/ai/COMMUNICATION_INTELLIGENCE_ENGINE.md)                                                         | **Communication** — narrative, audiences, documentation, Story Graph             |
| [ArchViz Intelligence Engine](docs/ai/ARCHVIZ_INTELLIGENCE_ENGINE.md)                                                                     | **ArchViz** — camera, render, visual narrative, Visual Knowledge Graph           |
| [Site Intelligence Engine](docs/ai/SITE_INTELLIGENCE_ENGINE.md)                                                                           | **Site intelligence** — terrain, solar, optimized implantation                   |
| [Environmental Intelligence Engine](docs/ai/ENVIRONMENTAL_INTELLIGENCE_ENGINE.md)                                                         | **Environmental intelligence** — climate, ecology, bioclimatic strategy          |
| [Spatial Intelligence Engine](docs/ai/SPATIAL_INTELLIGENCE_ENGINE.md)                                                                     | **Spatial intelligence** — program, circulation, optimized layout                |
| [Behavioral Intelligence Engine](docs/ai/BEHAVIORAL_INTELLIGENCE_ENGINE.md)                                                               | **Behavioral intelligence** — human flows, experience, crowd behavior            |
| [Sustainability Intelligence Engine](docs/ai/SUSTAINABILITY_INTELLIGENCE_ENGINE.md)                                                       | **Sustainability intelligence** — building performance, carbon, energy           |
| [Certification Intelligence Engine](docs/ai/CERTIFICATION_INTELLIGENCE_ENGINE.md)                                                         | **Certification intelligence** — LEED, WELL, BREEAM, voluntary credits           |
| [Cost Intelligence Engine](docs/ai/COST_INTELLIGENCE_ENGINE.md)                                                                           | **Cost intelligence** — CAPEX, OPEX, LCC, value engineering                      |
| [Construction Intelligence Engine](docs/ai/CONSTRUCTION_INTELLIGENCE_ENGINE.md)                                                           | **Construction intelligence** — sequencing, logistics, buildability              |
| [Fabrication Intelligence Engine](docs/ai/FABRICATION_INTELLIGENCE_ENGINE.md)                                                             | **Fabrication intelligence** — CNC, nesting, digital manufacturing               |
| [Orchestration Intelligence Engine](docs/ai/ORCHESTRATION_INTELLIGENCE_ENGINE.md)                                                         | **Orchestration** — engine coordination, Rhino/GH sync                           |
| [Parametric Intelligence Framework](docs/ai/PARAMETRIC_INTELLIGENCE_FRAMEWORK.md)                                                         | **Parametric framework** — strategy, libraries, versioning                       |
| [AI Stack Index](docs/ai/AI_STACK_INDEX.md)                                                                                               | **Unified AI stack** — layers and pipeline                                       |
| [AI Platform Architecture](docs/AI_PLATFORM_ARCHITECTURE.md)                                                                              | AI runtime, gateway, RAG (implementation)                                        |

## Next Sprint

Sprint 3 — domain event bus / messaging (Roadmap Phase 3). See [Roadmap 2.0](docs/ROADMAP_2_0.md).
