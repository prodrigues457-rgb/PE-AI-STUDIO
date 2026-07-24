# PE AI Studio — Engineering Governance

## Document Metadata

| Field                      | Value                                                                |
| -------------------------- | -------------------------------------------------------------------- |
| **Version**                | 3.24                                                                 |
| **Status**                 | Active                                                               |
| **Architecture Version**   | 1.0                                                                  |
| **Implementation Version** | Sprint 2                                                             |
| **Related Sprint**         | 2                                                                    |
| **Related ADRs**           | ADR-0001, ADR-0019, ADR-0020, ADR-0024, ADR-0025, ADR-0026, ADR-0027 |
| **Owner**                  | Chief architect                                                      |
| **Last Reviewed**          | 2026-07-23                                                           |

**Date:** 2026-07-22  
**Audience:** Architects, senior engineers, technical leads, reviewers

This document is the **authoritative governance reference** for PE AI Studio. It defines documentation hierarchy, architectural change process, ownership, and quality gates. The **Architecture Baseline v1.0** — normative reference for all CA and DEV documents — is defined in [Architecture Baseline & Governance](development/ARCHITECTURE_BASELINE_GOVERNANCE.md) (DEV30-PEAI-2026). The **official stable release** is [Architecture Release 1.0](../releases/v1.0/ARCHITECTURE_RELEASE.md) (AR01-PEAI-2026). **Engineering Governance** — maximum implementation authority — is defined in [Engineering Governance Architecture](engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) (ENG01-PEAI-2026). **Engineering Blueprint** — engineering blueprint authority — is defined in [Engineering Blueprint](engineering/ENGINEERING_BLUEPRINT.md) (ENG02-PEAI-2026). **Repository Architecture** — maximum monorepo authority — is defined in [Repository Architecture](engineering/REPOSITORY_ARCHITECTURE.md) (ENG13-PEAI-2026). **Package Architecture** — official package registry — is defined in [Package Architecture](engineering/PACKAGE_ARCHITECTURE.md) (ENG03-PEAI-2026). **Build & Workspace Architecture** — official build system — is defined in [Build & Workspace Architecture](engineering/BUILD_WORKSPACE_ARCHITECTURE.md) (ENG04-PEAI-2026). **Dependency Architecture** — official dependency graph — is defined in [Dependency Architecture](engineering/DEPENDENCY_ARCHITECTURE.md) (ENG05-PEAI-2026). **Quality Assurance Architecture** — official quality gates — is defined in [Quality Assurance Architecture](engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) (ENG06-PEAI-2026). **Testing Architecture** — official test taxonomy and matrix — is defined in [Testing Architecture](engineering/TESTING_ARCHITECTURE.md) (ENG07-PEAI-2026). **Release Engineering Architecture** — official release lifecycle and pipelines — is defined in [Release Engineering Architecture](engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) (ENG08-PEAI-2026). **Security Architecture** — official security controls and gates — is defined in [Security Architecture](engineering/SECURITY_ARCHITECTURE.md) (ENG09-PEAI-2026). **Observability Architecture** — official logging, metrics, tracing, and alerting — is defined in [Observability Architecture](engineering/OBSERVABILITY_ARCHITECTURE.md) (ENG10-PEAI-2026). **Performance Engineering Architecture** — official performance budgets and optimization — is defined in [Performance Engineering Architecture](engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) (ENG11-PEAI-2026). **Developer Experience Architecture** — official onboarding, CLI, templates, and IDE integration — is defined in [Developer Experience Architecture](engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) (ENG12-PEAI-2026). **Core SDK Implementation Architecture** — official executable Core SDK foundation — is defined in [Core SDK Implementation Architecture](implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) (IMP01-PEAI-2026). **Runtime Implementation Architecture** — official runtime execution host implementation — is defined in [Runtime Implementation Architecture](implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) (IMP02-PEAI-2026). **Memory Engine Implementation Architecture** — official cognitive memory subsystem — is defined in [Memory Engine Implementation Architecture](implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP03-PEAI-2026). **Knowledge Engine Implementation Architecture** — official cognitive knowledge subsystem — is defined in [Knowledge Engine Implementation Architecture](implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP04-PEAI-2026). **Intent Engine Implementation Architecture** — official intent interpretation subsystem — is defined in [Intent Engine Implementation Architecture](implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP05-PEAI-2026). **Workflow Engine Implementation Architecture** — official workflow composition subsystem — is defined in [Workflow Engine Implementation Architecture](implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP06-PEAI-2026). **Planning Engine Implementation Architecture** — official planning subsystem — is defined in [Planning Engine Implementation Architecture](implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP07-PEAI-2026). **Task Execution Engine Implementation Architecture** — official task execution subsystem — is defined in [Task Execution Engine Implementation Architecture](implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP08-PEAI-2026). **Agent Coordination Engine Implementation Architecture** — official agent coordination subsystem — is defined in [Agent Coordination Engine Implementation Architecture](implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP09-PEAI-2026). **Tool Invocation Engine Implementation Architecture** — official tool invocation subsystem — is defined in [Tool Invocation Engine Implementation Architecture](implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP10-PEAI-2026). **Session Engine Implementation Architecture** — official session subsystem — is defined in [Session Engine Implementation Architecture](implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP11-PEAI-2026). **Conversation Engine Implementation Architecture** — official conversation subsystem — is defined in [Conversation Engine Implementation Architecture](implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP12-PEAI-2026). **Human Interaction Engine Implementation Architecture** — official human interaction subsystem — is defined in [Human Interaction Engine Implementation Architecture](implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP13-PEAI-2026). **Briefing Intelligence Architecture** — maximum authority on briefing interpretation — is defined in [Briefing Intelligence Architecture](architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md) (DOC01-PEAI-2026). **Autonomous Execution Architecture** — maximum authority on autonomous execution — is defined in [Autonomous Execution Architecture](architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md) (AUT01-PEAI-2026). **Rhino Autonomous Agent Architecture** — maximum authority on Rhino autonomous agent — is defined in [Rhino Autonomous Agent Architecture](architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) (AUT02-PEAI-2026). **Grasshopper Autonomous Agent Architecture** — maximum authority on Grasshopper autonomous agent — is defined in [Grasshopper Autonomous Agent Architecture](architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) (AUT03-PEAI-2026). **OpenAI Cognitive Runtime Architecture** — maximum authority on OpenAI Responses API integration — is defined in [OpenAI Cognitive Runtime Architecture](architecture/OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) (AUT14-PEAI-2026). **Software Orchestrator Architecture** — maximum authority on multi-software orchestration — is defined in [Software Orchestrator Architecture](architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) (AUT15-PEAI-2026). **Decision Intelligence Architecture** — maximum authority on cognitive decision-making — is defined in [Decision Intelligence Architecture](architecture/DECISION_INTELLIGENCE_ARCHITECTURE.md) (DEC01-PEAI-2026). **Architectural Decision Engine Architecture** — POST-IT 03 · 05 · 12 — is defined in [Architectural Decision Engine Architecture](architecture/ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) (DEC02-PEAI-2026). **Multi-Criteria Evaluation Engine Architecture** — is defined in [Multi-Criteria Evaluation Engine Architecture](architecture/MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) (DEC03-PEAI-2026). **Architectural Constraint Engine Architecture** — is defined in [Architectural Constraint Engine Architecture](architecture/ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) (DEC04-PEAI-2026). **Optimization Engine Architecture** — is defined in [Optimization Engine Architecture](architecture/OPTIMIZATION_ENGINE_ARCHITECTURE.md) (DEC05-PEAI-2026). **Explainability Engine Architecture** — is defined in [Explainability Engine Architecture](architecture/EXPLAINABILITY_ENGINE_ARCHITECTURE.md) (DEC06-PEAI-2026). **Capability Routing Architecture** — maximum authority on agent · tool · software routing — is defined in [Capability Routing Architecture](architecture/CAPABILITY_ROUTING_ARCHITECTURE.md) (DEC07-PEAI-2026). **Architectural Intent Language Architecture** — maximum authority on the AIL intermediate language — is defined in [Architectural Intent Language Architecture](architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) (DEC08-PEAI-2026). **PE AI Core Runtime Architecture** — POST-IT 02 · 03 · 11 · 12 — is defined in [PE AI Core Runtime Architecture](architecture/PE_AI_CORE_RUNTIME_ARCHITECTURE.md) (KRN01-PEAI-2026). **Agent Orchestrator Kernel Architecture** — is defined in [Agent Orchestrator Kernel Architecture](architecture/AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md) (KRN02-PEAI-2026). **Workflow Kernel Architecture** — is defined in [Workflow Kernel Architecture](architecture/WORKFLOW_KERNEL_ARCHITECTURE.md) (KRN03-PEAI-2026). **Execution Graph Kernel Architecture** — is defined in [Execution Graph Kernel Architecture](architecture/EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md) (KRN04-PEAI-2026). **State Machine Kernel Architecture** — is defined in [State Machine Kernel Architecture](architecture/STATE_MACHINE_KERNEL_ARCHITECTURE.md) (KRN05-PEAI-2026). **Task Scheduler Kernel Architecture** — is defined in [Task Scheduler Kernel Architecture](architecture/TASK_SCHEDULER_KERNEL_ARCHITECTURE.md) (KRN06-PEAI-2026). **Dependency Resolver Kernel Architecture** — is defined in [Dependency Resolver Kernel Architecture](architecture/DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md) (KRN07-PEAI-2026). **Context Kernel Architecture** — is defined in [Context Kernel Architecture](architecture/CONTEXT_KERNEL_ARCHITECTURE.md) (KRN08-PEAI-2026). **Capability Registry Kernel Architecture** — is defined in [Capability Registry Kernel Architecture](architecture/CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md) (KRN09-PEAI-2026). **Plugin Manager Kernel Architecture** — is defined in [Plugin Manager Kernel Architecture](architecture/PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md) (KRN10-PEAI-2026). **Project Memory Architecture** — POST-IT 10 · 11 · 12 — is defined in [Project Memory Architecture](architecture/PROJECT_MEMORY_ARCHITECTURE.md) (MEM01-PEAI-2026). **Knowledge Memory Engine Architecture** — is defined in [Knowledge Memory Engine Architecture](architecture/KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md) (MEM02-PEAI-2026). **Client Memory Engine Architecture** — is defined in [Client Memory Engine Architecture](architecture/CLIENT_MEMORY_ENGINE_ARCHITECTURE.md) (MEM03-PEAI-2026). **Design History Engine Architecture** — is defined in [Design History Engine Architecture](architecture/DESIGN_HISTORY_ENGINE_ARCHITECTURE.md) (MEM04-PEAI-2026). **Semantic Search Engine Architecture** — is defined in [Semantic Search Engine Architecture](architecture/SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md) (MEM05-PEAI-2026). **Version Graph Engine Architecture** — is defined in [Version Graph Engine Architecture](architecture/VERSION_GRAPH_ENGINE_ARCHITECTURE.md) (MEM06-PEAI-2026). **Embedding Engine Architecture** — is defined in [Embedding Engine Architecture](architecture/EMBEDDING_ENGINE_ARCHITECTURE.md) (MEM07-PEAI-2026). **Retrieval Engine Architecture** — is defined in [Retrieval Engine Architecture](architecture/RETRIEVAL_ENGINE_ARCHITECTURE.md) (MEM08-PEAI-2026). **Memory Optimization Engine Architecture** — is defined in [Memory Optimization Engine Architecture](architecture/MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md) (MEM09-PEAI-2026). **Long-Term Memory Architecture** — is defined in [Long-Term Memory Architecture](architecture/LONG_TERM_MEMORY_ARCHITECTURE.md) (MEM10-PEAI-2026). **Architecture Intelligence Architecture** — maximum authority on architectural knowledge domain — is defined in [Architecture Intelligence Architecture](architecture/ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) (INT01-PEAI-2026). **Terrain Intelligence Architecture** — POST-IT 06 — is defined in [Terrain Intelligence Architecture](architecture/TERRAIN_INTELLIGENCE_ARCHITECTURE.md) (INT02-PEAI-2026). **Solar Intelligence Architecture** — POST-IT 07 — is defined in [Solar Intelligence Architecture](architecture/SOLAR_INTELLIGENCE_ARCHITECTURE.md) (INT03-PEAI-2026). **Climate Intelligence Architecture** — POST-IT 08 — is defined in [Climate Intelligence Architecture](architecture/CLIMATE_INTELLIGENCE_ARCHITECTURE.md) (INT04-PEAI-2026). **Regulatory Intelligence Architecture** — POST-IT 09 — is defined in [Regulatory Intelligence Architecture](architecture/REGULATORY_INTELLIGENCE_ARCHITECTURE.md) (INT05-PEAI-2026). **Architectural Design Intelligence Architecture** — POST-IT 05 · 12 — is defined in [Architectural Design Intelligence Architecture](architecture/ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) (DES01-PEAI-2026). **Computational Design Intelligence Architecture** — POST-IT 04 · 11 — is defined in [Computational Design Intelligence Architecture](architecture/COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) (DES02-PEAI-2026). **Site Planning Intelligence Architecture** — unifies INT02–INT05 — is defined in [Site Planning Intelligence Architecture](architecture/SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md) (DES03-PEAI-2026). **Architectural Style Intelligence Architecture** — style principles — is defined in [Architectural Style Intelligence Architecture](architecture/ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md) (DES06-PEAI-2026). For **Executive Directives** (phase authorization), see [directives/EXECUTIVE_DIRECTIVE_001.md](directives/EXECUTIVE_DIRECTIVE_001.md). For the **Engineering Charter** (golden rules, oath, daily framework), see [ENGINEERING_GOLDEN_RULES.md](ENGINEERING_GOLDEN_RULES.md). For day-to-day engineering workflow, see the [Engineering Manual](ENGINEERING_MANUAL.md). For program execution (v1.2→v2.0), see the [Master Engineering Program](MASTER_PROGRAM.md). For architecture navigation, see the [Architecture Index](architecture/README.md).

---

## 1. Documentation Authority Hierarchy

When documents conflict, resolve in this order — **lower number wins**:

| Priority | Document                                                                                                                         | Role                                                                   |
| -------- | -------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| 1        | [Constitution](00_Constitution.md)                                                                                               | Inviolable product principles — never overridden                       |
| 2        | [**Executive Directives**](directives/README.md)                                                                                 | **CTO phase decisions** — ED-PEAI-001 Implementation authorized        |
| 3        | [**Engineering Golden Rules**](ENGINEERING_GOLDEN_RULES.md)                                                                      | **Charter of Principles** — manifesto, golden rules, oath              |
| 4        | [**Engineering OS**](ENGINEERING_OS.md)                                                                                          | **Engineering Constitution** — values, process, RACI, SLAs, checklists |
| 5        | [Software Architecture Bible](Software_Architecture_Bible.md)                                                                    | Architecture v1.0 specification (frozen)                               |
| 6        | [ADRs](../adr/README.md)                                                                                                         | Accepted architectural decisions                                       |
| 7        | [EDRs](../edr/README.md)                                                                                                         | Approved engineering implementation decisions                          |
| 8        | [Layer Architecture](architecture/README.md#layer-architecture)                                                                  | Implementation-layer reference                                         |
| 9        | [C4 Model](c4/README.md)                                                                                                         | Structural views (Levels 1–4)                                          |
| 10       | [Sprint Validation](SPRINT_1.4_VALIDATION.md)                                                                                    | Current code implementation status                                     |
| 11       | [Development Guide](../DEVELOPMENT.md)                                                                                           | Developer setup and commands                                           |
| 12       | [Monorepo Architecture](development/MONOREPO_ARCHITECTURE.md)                                                                    | Code organization authority — DEV01                                    |
| 13       | [Core SDK Architecture](development/CORE_SDK_ARCHITECTURE.md)                                                                    | Core SDK authority — DEV02                                             |
| 14       | [Runtime Architecture](development/RUNTIME_ARCHITECTURE.md)                                                                      | Runtime authority — DEV03                                              |
| 15       | [Rhino Plugin Architecture](development/RHINO_PLUGIN_ARCHITECTURE.md)                                                            | Rhino plugin authority — DEV04                                         |
| 16       | [Rhino Observer Architecture](development/RHINO_OBSERVER_ARCHITECTURE.md)                                                        | Rhino Observer authority — DEV05                                       |
| 17       | [Rhino Command Engine Architecture](development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                                            | Rhino Command Engine authority — DEV06                                 |
| 18       | [Rhino Context Synchronization Architecture](development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)                          | Context Synchronization authority — DEV07                              |
| 19       | [Grasshopper Platform Architecture](development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                                            | Grasshopper Platform authority — DEV08                                 |
| 20       | [Grasshopper Definition Model](development/GRASSHOPPER_DEFINITION_MODEL.md)                                                      | Definition Model authority — DEV09                                     |
| 21       | [Parametric Semantic Graph Architecture](development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                                  | PSG authority — DEV10                                                  |
| 22       | [Grasshopper Definition Lifecycle Architecture](development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)                    | Definition Lifecycle authority — DEV11                                 |
| 23       | [Grasshopper Execution Model Architecture](development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                              | Execution Model authority — DEV12                                      |
| 24       | [Parametric Component Model Architecture](development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                                | PCM authority — DEV13                                                  |
| 25       | [Grasshopper Observer Architecture](development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                                            | Grasshopper Observer authority — DEV14                                 |
| 26       | [Grasshopper Context Synchronization Architecture](development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)              | GH Context Sync authority — DEV15                                      |
| 27       | [Grasshopper Command Engine Architecture](development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                                | GH Command Engine authority — DEV16                                    |
| 28       | [Grasshopper Generation Engine Architecture](development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)                          | GH Generation Engine authority — DEV17                                 |
| 29       | [Grasshopper Analysis Engine Architecture](development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                              | GH Analysis Engine authority — DEV18                                   |
| 30       | [Grasshopper Debug Engine Architecture](development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                                    | GH Debug Engine authority — DEV19                                      |
| 31       | [Intent Orchestration Architecture](development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                                            | Intent Orchestration authority — DEV20                                 |
| 32       | [Planning Architecture](development/PLANNING_ARCHITECTURE.md)                                                                    | Planning authority — DEV21                                             |
| 33       | [Task Execution Architecture](development/TASK_EXECUTION_ARCHITECTURE.md)                                                        | Task Execution authority — DEV22                                       |
| 34       | [Agent Coordination Architecture](development/AGENT_COORDINATION_ARCHITECTURE.md)                                                | Agent Coordination authority — DEV23                                   |
| 35       | [Tool Invocation Architecture](development/TOOL_INVOCATION_ARCHITECTURE.md)                                                      | Tool Invocation authority — DEV24                                      |
| 36       | [Multi-Agent Collaboration Architecture](development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                                  | Multi-Agent Collaboration authority — DEV25                            |
| 37       | [Workflow Architecture](development/WORKFLOW_ARCHITECTURE.md)                                                                    | Workflow authority — DEV26                                             |
| 38       | [Session Architecture](development/SESSION_ARCHITECTURE.md)                                                                      | Session authority — DEV27                                              |
| 39       | [Conversation Architecture](development/CONVERSATION_ARCHITECTURE.md)                                                            | Conversation authority — DEV28                                         |
| 40       | [Human Interaction Architecture](development/HUMAN_INTERACTION_ARCHITECTURE.md)                                                  | Human Interaction authority — DEV29                                    |
| 41       | [Architecture Baseline & Governance](development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                            | Architecture Baseline authority — DEV30                                |
| 42       | [Architecture Release 1.0](../releases/v1.0/ARCHITECTURE_RELEASE.md)                                                             | Official architecture release — AR01                                   |
| 43       | [Architecture Conformance Report](../releases/v1.0/CONFORMANCE_REPORT.md)                                                        | Baseline audit — AR01-CR — Certified                                   |
| 44       | [Engineering Governance Architecture](engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                        | Maximum engineering authority — ENG01                                  |
| 45       | [Repository Architecture](engineering/REPOSITORY_ARCHITECTURE.md)                                                                | Maximum repository authority — ENG13                                   |
| 46       | [Package Architecture](engineering/PACKAGE_ARCHITECTURE.md)                                                                      | Maximum package authority — ENG03                                      |
| 47       | [Build & Workspace Architecture](engineering/BUILD_WORKSPACE_ARCHITECTURE.md)                                                    | Build & workspace authority — ENG04                                    |
| 48       | [Dependency Architecture](engineering/DEPENDENCY_ARCHITECTURE.md)                                                                | Dependency authority — ENG05                                           |
| 49       | [Quality Assurance Architecture](engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                  | Quality assurance authority — ENG06                                    |
| 50       | [Testing Architecture](engineering/TESTING_ARCHITECTURE.md)                                                                      | Testing architecture authority — ENG07                                 |
| 51       | [Release Engineering Architecture](engineering/RELEASE_ENGINEERING_ARCHITECTURE.md)                                              | Release engineering authority — ENG08                                  |
| 52       | [Security Architecture](engineering/SECURITY_ARCHITECTURE.md)                                                                    | Security architecture authority — ENG09                                |
| 53       | [Observability Architecture](engineering/OBSERVABILITY_ARCHITECTURE.md)                                                          | Observability architecture authority — ENG10                           |
| 54       | [Performance Engineering Architecture](engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                      | Performance engineering authority — ENG11                              |
| 55       | [Developer Experience Architecture](engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                            | Developer experience authority — ENG12                                 |
| 56       | [Core SDK Implementation Architecture](implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | Core SDK implementation authority — IMP01                              |
| 57       | [Runtime Implementation Architecture](implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | Runtime implementation authority — IMP02                               |
| 58       | [Memory Engine Implementation Architecture](implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Memory engine implementation authority — IMP03                         |
| 59       | [Knowledge Engine Implementation Architecture](implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Knowledge engine implementation authority — IMP04                      |
| 60       | [Intent Engine Implementation Architecture](implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Intent engine implementation authority — IMP05                         |
| 61       | [Workflow Engine Implementation Architecture](implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Workflow engine implementation authority — IMP06                       |
| 62       | [Planning Engine Implementation Architecture](implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Planning engine implementation authority — IMP07                       |
| 63       | [Task Execution Engine Implementation Architecture](implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | Task execution engine implementation authority — IMP08                 |
| 64       | [Agent Coordination Engine Implementation Architecture](implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Agent coordination engine implementation authority — IMP09             |
| 65       | [Tool Invocation Engine Implementation Architecture](implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Tool invocation engine implementation authority — IMP10                |
| 66       | [Session Engine Implementation Architecture](implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Session engine implementation authority — IMP11                        |
| 67       | [Conversation Engine Implementation Architecture](implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | Conversation engine implementation authority — IMP12                   |
| 68       | [Human Interaction Engine Implementation Architecture](implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | Human interaction engine implementation authority — IMP13              |
| 69       | [Briefing Intelligence Architecture](architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                         | Briefing intelligence authority — DOC01                                |
| 70       | [Autonomous Execution Architecture](architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                           | Autonomous execution authority — AUT01                                 |
| 71       | [Rhino Autonomous Agent Architecture](architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                       | Rhino autonomous agent authority — AUT02                               |
| 72       | [Grasshopper Autonomous Agent Architecture](architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                           | Grasshopper autonomous agent authority — AUT03                         |
| 73       | [OpenAI Cognitive Runtime Architecture](architecture/OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md)                                   | OpenAI cognitive runtime authority — AUT14                             |
| 74       | [Software Orchestrator Architecture](architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                         | Software orchestrator authority — AUT15                                |
| 75       | [Decision Intelligence Architecture](architecture/DECISION_INTELLIGENCE_ARCHITECTURE.md)                                         | Decision intelligence authority — DEC01                                |
| 76       | [Architectural Decision Engine Architecture](architecture/ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md)                         | Architectural decision engine authority — DEC02                        |
| 77       | [Multi-Criteria Evaluation Engine Architecture](architecture/MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md)                   | Multi-criteria evaluation engine authority — DEC03                     |
| 78       | [Architecture Intelligence Architecture](architecture/ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md)                                 | Architecture intelligence authority — INT01                            |
| 79       | [Terrain Intelligence Architecture](architecture/TERRAIN_INTELLIGENCE_ARCHITECTURE.md)                                           | Terrain intelligence authority — INT02                                 |
| 80       | [Solar Intelligence Architecture](architecture/SOLAR_INTELLIGENCE_ARCHITECTURE.md)                                               | Solar intelligence authority — INT03                                   |
| 81       | [Climate Intelligence Architecture](architecture/CLIMATE_INTELLIGENCE_ARCHITECTURE.md)                                           | Climate intelligence authority — INT04                                 |
| 82       | [Regulatory Intelligence Architecture](architecture/REGULATORY_INTELLIGENCE_ARCHITECTURE.md)                                     | Regulatory intelligence authority — INT05                              |
| 83       | [Architectural Design Intelligence Architecture](architecture/ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md)                 | Architectural design process authority — DES01                         |
| 84       | [Computational Design Intelligence Architecture](architecture/COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md)                 | Computational design authority — DES02                                 |
| 85       | [Site Planning Intelligence Architecture](architecture/SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md)                               | Site planning authority — DES03                                        |
| 86       | [Architectural Style Intelligence Architecture](architecture/ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md)                   | Architectural style principles authority — DES06                       |
| 87       | [Architectural Constraint Engine Architecture](architecture/ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md)                     | Architectural constraint engine authority — DEC04                      |
| 88       | [Optimization Engine Architecture](architecture/OPTIMIZATION_ENGINE_ARCHITECTURE.md)                                             | Optimization engine authority — DEC05                                  |
| 89       | [Explainability Engine Architecture](architecture/EXPLAINABILITY_ENGINE_ARCHITECTURE.md)                                         | Explainability engine authority — DEC06                                |
| 90       | [Capability Routing Architecture](architecture/CAPABILITY_ROUTING_ARCHITECTURE.md)                                               | Capability routing authority — DEC07                                   |
| 91       | [Architectural Intent Language Architecture](architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                         | Architectural Intent Language authority — DEC08                        |
| 92       | [PE AI Core Runtime Architecture](architecture/PE_AI_CORE_RUNTIME_ARCHITECTURE.md)                                               | Core runtime kernel authority — KRN01                                  |
| 93       | [Agent Orchestrator Kernel Architecture](architecture/AGENT_ORCHESTRATOR_KERNEL_ARCHITECTURE.md)                                 | Agent orchestrator kernel authority — KRN02                            |
| 94       | [Workflow Kernel Architecture](architecture/WORKFLOW_KERNEL_ARCHITECTURE.md)                                                     | Workflow kernel authority — KRN03                                      |
| 95       | [Execution Graph Kernel Architecture](architecture/EXECUTION_GRAPH_KERNEL_ARCHITECTURE.md)                                       | Execution graph kernel authority — KRN04                               |
| 96       | [State Machine Kernel Architecture](architecture/STATE_MACHINE_KERNEL_ARCHITECTURE.md)                                           | State machine kernel authority — KRN05                                 |
| 97       | [Task Scheduler Kernel Architecture](architecture/TASK_SCHEDULER_KERNEL_ARCHITECTURE.md)                                         | Task scheduler kernel authority — KRN06                                |
| 98       | [Dependency Resolver Kernel Architecture](architecture/DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md)                               | Dependency resolver kernel authority — KRN07                           |
| 99       | [Context Kernel Architecture](architecture/CONTEXT_KERNEL_ARCHITECTURE.md)                                                       | Context kernel authority — KRN08                                       |
| 100      | [Capability Registry Kernel Architecture](architecture/CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md)                               | Capability registry kernel authority — KRN09                           |
| 101      | [Plugin Manager Kernel Architecture](architecture/PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md)                                         | Plugin manager kernel authority — KRN10                                |
| 102      | [Project Memory Architecture](architecture/PROJECT_MEMORY_ARCHITECTURE.md)                                                       | Project memory authority — MEM01                                       |
| 103      | [Knowledge Memory Engine Architecture](architecture/KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)                                     | Knowledge memory engine authority — MEM02                              |
| 104      | [Client Memory Engine Architecture](architecture/CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)                                           | Client memory engine authority — MEM03                                 |
| 105      | [Design History Engine Architecture](architecture/DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)                                         | Design history engine authority — MEM04                                |
| 106      | [Semantic Search Engine Architecture](architecture/SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)                                       | Semantic search engine authority — MEM05                               |
| 107      | [Version Graph Engine Architecture](architecture/VERSION_GRAPH_ENGINE_ARCHITECTURE.md)                                           | Version graph engine authority — MEM06                                 |
| 108      | [Embedding Engine Architecture](architecture/EMBEDDING_ENGINE_ARCHITECTURE.md)                                                   | Embedding engine authority — MEM07                                     |
| 109      | [Retrieval Engine Architecture](architecture/RETRIEVAL_ENGINE_ARCHITECTURE.md)                                                   | Retrieval engine authority — MEM08                                     |
| 110      | [Memory Optimization Engine Architecture](architecture/MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md)                               | Memory optimization engine authority — MEM09                           |
| 111      | [Long-Term Memory Architecture](architecture/LONG_TERM_MEMORY_ARCHITECTURE.md)                                                   | Long-term memory authority — MEM10                                     |
| 112      | [Rhino Execution Engine Architecture](architecture/RHINO_EXECUTION_ENGINE_ARCHITECTURE.md)                                       | Rhino execution engine authority — AUT04                               |
| 113      | [Grasshopper Execution Engine Architecture](architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md)                           | Grasshopper execution engine authority — AUT05                         |
| 114      | [Revit Execution Engine Architecture](architecture/REVIT_EXECUTION_ENGINE_ARCHITECTURE.md)                                       | Revit execution engine authority — AUT06                               |
| 115      | [QGIS Execution Engine Architecture](architecture/QGIS_EXECUTION_ENGINE_ARCHITECTURE.md)                                         | QGIS execution engine authority — AUT07                                |
| 116      | [AutoCAD Execution Engine Architecture](architecture/AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md)                                   | AutoCAD execution engine authority — AUT08                             |
| 117      | [3ds Max Execution Engine Architecture](architecture/THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md)                               | 3ds Max execution engine authority — AUT09                             |
| 118      | [Render Pipeline Engine Architecture](architecture/RENDER_PIPELINE_ENGINE_ARCHITECTURE.md)                                       | Render pipeline engine authority — AUT10                               |
| 119      | [Document Generation Engine Architecture](architecture/DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md)                               | Document generation engine authority — AUT11                           |
| 120      | [BIM Coordination Engine Architecture](architecture/BIM_COORDINATION_ENGINE_ARCHITECTURE.md)                                     | BIM coordination engine authority — AUT12                              |
| 121      | [Validation Execution Engine Architecture](architecture/VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md)                             | Validation execution engine authority — AUT13                          |
| 122      | [Engineering Blueprint](engineering/ENGINEERING_BLUEPRINT.md)                                                                    | Engineering blueprint authority — ENG02                                |
| 123      | [Execution Sprints Index](sprints/EXECUTION_SPRINTS.md)                                                                          | Execution sprint program index — SPR                                   |
| 124      | [Sprint 01 — Foundation](sprints/SPRINT_01_FOUNDATION.md)                                                                        | Foundation sprint authority — SPR01                                    |
| 125      | [Sprint 02 — Memory Engine](sprints/SPRINT_02_MEMORY_ENGINE.md)                                                                  | Memory sprint authority — SPR02                                        |
| 126      | [Sprint 03 — Decision Engine](sprints/SPRINT_03_DECISION_ENGINE.md)                                                              | Decision sprint authority — SPR03                                      |
| 127      | [Sprint 04 — Rhino Execution](sprints/SPRINT_04_RHINO_EXECUTION.md)                                                              | Rhino execution sprint authority — SPR04                               |
| 128      | [Sprint 05 — Grasshopper Execution](sprints/SPRINT_05_GRASSHOPPER_EXECUTION.md)                                                  | Grasshopper execution sprint authority — SPR05                         |
| 129      | [Sprint 06 — Project Intelligence](sprints/SPRINT_06_PROJECT_INTELLIGENCE.md)                                                    | Project intelligence sprint authority — SPR06                          |
| 130      | [Sprint 07 — Workflow Execution](sprints/SPRINT_07_WORKFLOW_EXECUTION.md)                                                        | Workflow sprint authority — SPR07                                      |
| 131      | [Sprint 08 — Desktop Application](sprints/SPRINT_08_DESKTOP_APPLICATION.md)                                                      | Desktop sprint authority — SPR08                                       |
| 132      | [Sprint 09 — Architect Agent](sprints/SPRINT_09_ARCHITECT_AGENT.md)                                                              | Architect agent sprint authority — SPR09                               |
| 133      | [Sprint 10 — MVP 1.0](sprints/SPRINT_10_MVP.md)                                                                                  | MVP sprint authority — SPR10                                           |
| 134      | [ADR-0001 Architecture Freeze v1.0](governance/adrs/ADR-0001-architecture-freeze-v1.md)                                          | Architecture baseline freeze — ADR0001                                 |
| 135      | [ADR-0002 Rhino First Strategy](governance/adrs/ADR-0002-rhino-first-strategy.md)                                                | Rhino first strategy — ADR0002                                         |
| 136      | [ADR-0003 Memory Architecture](governance/adrs/ADR-0003-memory-architecture.md)                                                  | Memory architecture decision — ADR0003                                 |
| 137      | [ADR-0004 Plugin Architecture](governance/adrs/ADR-0004-plugin-architecture.md)                                                  | Plugin architecture decision — ADR0004                                 |
| 138      | [ADR-0005 Event Driven Execution](governance/adrs/ADR-0005-event-driven-execution.md)                                            | Event driven execution — ADR0005                                       |
| 139      | [RFC-0001 Request For Change](governance/rfc/RFC-0001-request-for-change.md)                                                     | RFC process template — RFC0001                                         |
| 140      | [RFC-0002 Architecture Review](governance/rfc/RFC-0002-architecture-review.md)                                                   | Architecture review process — RFC0002                                  |
| 141      | [RFC-0003 Implementation Review](governance/rfc/RFC-0003-implementation-review.md)                                               | Implementation review process — RFC0003                                |
| 142      | [RFC-0004 Release Readiness](governance/rfc/RFC-0004-release-readiness.md)                                                       | Release readiness gate — RFC0004                                       |
| 143      | [Master Implementation Roadmap](program/PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md)                                                 | Executive implementation roadmap — PGM01                               |
| 144      | [Package Implementation Matrix](program/PGM_02_PACKAGE_IMPLEMENTATION_MATRIX.md)                                                 | Package tracking — PGM02                                               |
| 145      | [Feature Implementation Matrix](program/PGM_03_FEATURE_IMPLEMENTATION_MATRIX.md)                                                 | Feature tracking — PGM03                                               |
| 146      | [Technical Debt Register](program/PGM_04_TECHNICAL_DEBT_REGISTER.md)                                                             | Technical debt register — PGM04                                        |
| 147      | [Release Roadmap](program/PGM_05_RELEASE_ROADMAP.md)                                                                             | Release roadmap — PGM05                                                |
| 148      | [Risk Register](program/PGM_06_RISK_REGISTER.md)                                                                                 | Risk register — PGM06                                                  |
| 149      | [Executive Dashboard](program/PGM_07_EXECUTIVE_DASHBOARD.md)                                                                     | Executive KPI dashboard — PGM07                                        |
| 150      | [Quality Dashboard](program/PGM_08_QUALITY_DASHBOARD.md)                                                                         | Quality metrics dashboard — PGM08                                      |
| 151      | [Developer Bootstrap](bootstrap/BOOT_00_DEVELOPER_BOOTSTRAP.md)                                                                  | Developer bootstrap authority — BOOT00                                 |

**Rule:** [Governance](GOVERNANCE.md) defines _process and ownership_. It does not override technical decisions recorded in higher-priority documents.

Historical audit reports (`*_ARCHITECTURE_REVIEW.md`, `*_MIGRATION_REPORT.md`) are **snapshots** — not current governance unless superseded by an ADR.

---

## 2. Architecture Authority

| Document                                                                                                            | Authority                                   |
| ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [Constitution](00_Constitution.md)                                                                                  | Product inviolables                         |
| [Software Architecture Bible](Software_Architecture_Bible.md)                                                       | Platform structure v1.0                     |
| [ADR Index](../adr/README.md)                                                                                       | Decision registry (0001–0027)               |
| [Architecture Index](architecture/README.md)                                                                        | Architect landing page and layer docs       |
| [Monorepo Architecture](development/MONOREPO_ARCHITECTURE.md)                                                       | Code organization — DEV01-PEAI-2026         |
| [Core SDK Architecture](development/CORE_SDK_ARCHITECTURE.md)                                                       | Core SDK — DEV02-PEAI-2026                  |
| [Runtime Architecture](development/RUNTIME_ARCHITECTURE.md)                                                         | Runtime — DEV03-PEAI-2026                   |
| [Rhino Plugin Architecture](development/RHINO_PLUGIN_ARCHITECTURE.md)                                               | Rhino plugin — DEV04-PEAI-2026              |
| [Rhino Observer Architecture](development/RHINO_OBSERVER_ARCHITECTURE.md)                                           | Rhino Observer — DEV05-PEAI-2026            |
| [Rhino Command Engine Architecture](development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                               | Rhino Command Engine — DEV06-PEAI-2026      |
| [Rhino Context Synchronization Architecture](development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)             | Context Synchronization — DEV07-PEAI-2026   |
| [Grasshopper Platform Architecture](development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | Grasshopper Platform — DEV08-PEAI-2026      |
| [Grasshopper Definition Model](development/GRASSHOPPER_DEFINITION_MODEL.md)                                         | Definition Model — DEV09-PEAI-2026          |
| [Parametric Semantic Graph Architecture](development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | PSG — DEV10-PEAI-2026                       |
| [Grasshopper Definition Lifecycle Architecture](development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | Definition Lifecycle — DEV11-PEAI-2026      |
| [Grasshopper Execution Model Architecture](development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | Execution Model — DEV12-PEAI-2026           |
| [Parametric Component Model Architecture](development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | PCM — DEV13-PEAI-2026                       |
| [Grasshopper Observer Architecture](development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | Grasshopper Observer — DEV14-PEAI-2026      |
| [Grasshopper Context Synchronization Architecture](development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | GH Context Sync — DEV15-PEAI-2026           |
| [Grasshopper Command Engine Architecture](development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | GH Command Engine — DEV16-PEAI-2026         |
| [Grasshopper Generation Engine Architecture](development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | GH Generation Engine — DEV17-PEAI-2026      |
| [Grasshopper Analysis Engine Architecture](development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | GH Analysis Engine — DEV18-PEAI-2026        |
| [Grasshopper Debug Engine Architecture](development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | GH Debug Engine — DEV19-PEAI-2026           |
| [Intent Orchestration Architecture](development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                               | Intent Orchestration — DEV20-PEAI-2026      |
| [Planning Architecture](development/PLANNING_ARCHITECTURE.md)                                                       | Planning — DEV21-PEAI-2026                  |
| [Task Execution Architecture](development/TASK_EXECUTION_ARCHITECTURE.md)                                           | Task Execution — DEV22-PEAI-2026            |
| [Agent Coordination Architecture](development/AGENT_COORDINATION_ARCHITECTURE.md)                                   | Agent Coordination — DEV23-PEAI-2026        |
| [Tool Invocation Architecture](development/TOOL_INVOCATION_ARCHITECTURE.md)                                         | Tool Invocation — DEV24-PEAI-2026           |
| [Multi-Agent Collaboration Architecture](development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                     | Multi-Agent Collaboration — DEV25-PEAI-2026 |
| [Workflow Architecture](development/WORKFLOW_ARCHITECTURE.md)                                                       | Workflow — DEV26-PEAI-2026                  |
| [Session Architecture](development/SESSION_ARCHITECTURE.md)                                                         | Session — DEV27-PEAI-2026                   |
| [Conversation Architecture](development/CONVERSATION_ARCHITECTURE.md)                                               | Conversation — DEV28-PEAI-2026              |
| [Human Interaction Architecture](development/HUMAN_INTERACTION_ARCHITECTURE.md)                                     | Human Interaction — DEV29-PEAI-2026         |
| [Architecture Baseline & Governance](development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                               | Architecture Baseline — DEV30-PEAI-2026     |
| [Architecture Release 1.0](../releases/v1.0/ARCHITECTURE_RELEASE.md)                                                | Architecture Release — AR01-PEAI-2026       |
| [C4 Model](c4/README.md)                                                                                            | System → code structural views              |
| [PRD Index](04_PRD/README.md)                                                                                       | Bounded context behavior                    |

**Frozen boundary:** Architecture v1.0 (Bible). Changes to frozen boundaries require **CTO approval** and an **ADR**.

**Implementation truth:** [Sprint 1.4 Validation](SPRINT_1.4_VALIDATION.md) is authoritative for what is built today. Gate reports marked historical describe authorization records, not current repository state.

---

## 3. Conflict Resolution

```mermaid
flowchart TD
    conflict[Document conflict detected]
    hierarchy[Apply authority hierarchy §1]
    adrCheck{Resolved by existing ADR?}
    newAdr[Draft new ADR]
    syncDocs[Update affected T1 docs]
    conflict --> hierarchy --> adrCheck
    adrCheck -->|Yes| syncDocs
    adrCheck -->|No| newAdr --> syncDocs
```

| Step | Action                                                            |
| ---- | ----------------------------------------------------------------- |
| 1    | Identify conflicting documents and hierarchy level                |
| 2    | Higher-priority document prevails                                 |
| 3    | If ADR clarifies the conflict, follow ADR                         |
| 4    | If no ADR exists, **RFC → Discussão → ADR** before implementation |
| 5    | Update layer docs and C4 when ADR is accepted                     |
| 6    | Never edit accepted ADR decision text — supersede with new ADR    |

**Examples:**

- Constitution vs any doc → Constitution wins
- Bible vs layer doc → Bible wins unless ADR extends Bible
- ADR vs GOVERNANCE process note → ADR wins on technical decision; GOVERNANCE wins on process
- Sprint validation vs historical gate checklist → Sprint validation wins on code status

---

## 4. Architecture Ownership

| Concern                      | Owner                          | Gate                        |
| ---------------------------- | ------------------------------ | --------------------------- |
| Constitution compliance      | All engineers                  | Code review                 |
| Bible v1.0 frozen boundaries | CTO                            | ADR + CTO approval          |
| New / changed ADRs           | Engineering architecture       | ADR acceptance before code  |
| Layer architecture docs      | Architecture team / ADR author | Same PR as ADR or follow-up |
| C4 structural views          | Architecture team              | Sprint close or ADR         |
| Import boundaries            | CI (`make import-lint`)        | Every merge                 |
| Bounded context structure    | BC owner + architect           | Architecture review         |

---

## 5. Documentation Ownership

| Document class                    | Owner                             | Update trigger                      |
| --------------------------------- | --------------------------------- | ----------------------------------- |
| Constitution, Bible               | Product + architecture leadership | ADR + CTO approval only             |
| ADRs                              | Decision author                   | RFC → acceptance workflow           |
| Layer docs (`docs/architecture/`) | ADR author or tech lead           | ADR acceptance; sprint close        |
| C4 (`docs/c4/`)                   | Architect                         | Structural ADR or sprint close      |
| GOVERNANCE (this doc)             | Chief architect                   | Governance version bump             |
| Sprint validation                 | Tech lead                         | Sprint close                        |
| DEVELOPMENT.md                    | Engineering                       | Tooling or setup change             |
| Historical audits                 | —                                 | **Do not update** — mark Historical |

---

## 6. ADR Governance

Full registry: [adr/README.md](../adr/README.md)

### Rules

1. **No architectural change without an ADR.**
2. **ADRs are immutable once accepted.** Supersession creates a new ADR referencing the old one.
3. **ADRs that modify frozen v1.0 boundaries require CTO approval.**
4. **Every ADR references** the Bible chapter(s) it affects.
5. **Numbering is append-only** — never renumber accepted ADRs.

### Key ADRs (governance-critical)

| ADR                                                                        | Governs                                         |
| -------------------------------------------------------------------------- | ----------------------------------------------- |
| [ADR-0001 (Freeze)](governance/adrs/ADR-0001-architecture-freeze-v1.md)    | **Architecture freeze v1.0** — DOC–SPR baseline |
| [ADR-0002 (Rhino First)](governance/adrs/ADR-0002-rhino-first-strategy.md) | Primary execution environment                   |
| [ADR-0004 (Plugins)](governance/adrs/ADR-0004-plugin-architecture.md)      | External software integration                   |
| [ADR-0001 (Clean Architecture)](../adr/0001-clean-architecture-layers.md)  | Four-layer Clean Architecture                   |
| [ADR-0019](../adr/0019-platform-services-rename.md)                        | `src/studio/` replaces `src/platform/`          |
| [ADR-0020](../adr/0020-shared-kernel-layer-structure.md)                   | Shared kernel without `contracts/`              |
| [ADR-0024](../adr/0024-remove-shared-utils.md)                             | No `shared/utils/`                              |
| [ADR-0025](../adr/0025-presentation-layer.md)                              | Presentation Layer (`api/`)                     |
| [ADR-0026](../adr/0026-no-shared-contracts-layer.md)                       | No `shared/contracts/`                          |
| [ADR-0027](../adr/0027-repository-port-placement.md)                       | Ports in `domain/ports/`                        |

Reports: [ADR Registry Cleanup](ADR_REGISTRY_CLEANUP_REPORT.md) · [Port Location Decision](PORT_LOCATION_DECISION_REPORT.md)

### 6.1 Engineering Decision Records (EDR)

Full registry: [edr/README.md](../edr/README.md) · Standard: [governance/EDR_STANDARD.md](governance/EDR_STANDARD.md)

> **ADR ≠ EDR.** ADR = architectural decision. EDR = engineering implementation decision within Architecture v1.2.

| Rule                                 | Detail                                                                     |
| ------------------------------------ | -------------------------------------------------------------------------- |
| Mandatory EDR before merge           | See [EDR_STANDARD §6](governance/EDR_STANDARD.md#6-critérios-obrigatórios) |
| EDR immutable once Approved          | Supersede with new EDR                                                     |
| EDR must not contradict Accepted ADR | ADR wins on conflict                                                       |
| Link ADR parent                      | When implementing architectural intent                                     |
| Numbering append-only                | `edr/NNNN-{slug}.md`                                                       |

Lifecycle: `Proposed` → `Approved` → `Implemented` | `Rejected` · `Deprecated` · `Superseded` · `Archived`

---

## 7. Architecture Review Workflow

**Code Review oficial:** [governance/CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md) — **todo PR deve ser auditado** com checklist obrigatório, templates de review/aprovação/request changes, e critérios de merge/rejeição.

```mermaid
flowchart LR
    rfc[RFC Proposed]
    discuss[Discussao]
    adr[ADR Accepted]
    impl[Implementacao]
    review[Code Review]
    merge[Merge]
    rfc --> discuss --> adr --> impl --> review --> merge
```

| Phase             | Artefact                                                                             | Rule                                                                                   |
| ----------------- | ------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------- |
| **RFC**           | `rfc/NNNN-*.md`                                                                      | Proposes change; no production code                                                    |
| **Discussão**     | Review comments, plans                                                               | Resolves open questions                                                                |
| **ADR**           | `adr/NNNN-*.md`                                                                      | **Accepted before implementation**                                                     |
| **Implementação** | Code, tests, docs                                                                    | Same or follow-up PR                                                                   |
| **Review**        | PR template + [checklist](governance/templates/CODE_REVIEW_CHECKLIST.md) + `make ci` | Ver [CODE_REVIEW_PROCESS §8](governance/CODE_REVIEW_PROCESS.md#8-critérios-para-merge) |

### Architecture review checklist (PR)

Subset of the full [CODE_REVIEW_CHECKLIST](governance/templates/CODE_REVIEW_CHECKLIST.md):

- [ ] ADR exists and is Accepted (or PR is docs-only for accepted ADR)
- [ ] Layer boundaries respected ([ADR-0001](../adr/0001-clean-architecture-layers.md))
- [ ] Ports in `domain/ports/` ([ADR-0027](../adr/0027-repository-port-placement.md))
- [ ] No forbidden packages (§11)
- [ ] `make ci` passes
- [ ] Affected layer docs updated if structure changed

**Templates:** [PR](../../.github/pull_request_template.md) · [Review](governance/templates/REVIEW_TEMPLATE.md) · [Approval](governance/templates/APPROVAL_TEMPLATE.md) · [Request Changes](governance/templates/REQUEST_CHANGES_TEMPLATE.md)

**Planned gate:** `make architecture` per [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) — not yet in CI.

---

## 8. Documentation Review Workflow

Full freshness rules: [DOCUMENTATION_GOVERNANCE.md](DOCUMENTATION_GOVERNANCE.md). Implementation version registry: [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md).

| Event                         | Required documentation action                                  |
| ----------------------------- | -------------------------------------------------------------- |
| ADR accepted                  | Update `adr/README.md`; add to affected layer doc Related ADRs |
| Code changes layer boundaries | Update relevant layer architecture doc in same PR              |
| Sprint close                  | Update sprint validation report; review layer doc accuracy     |
| New bounded context           | Update C4 Level 4; add PRD reference                           |
| Historical audit              | Mark **Historical** — do not treat as live rules               |

**Anti-drift rule:** If a PR changes `src/` structure, ports, or public API, it **must** include updates to affected architecture documentation or be blocked at review.

---

## 9. Layer Ownership

### Terminology

| Layer (docs)       | Folder            | Owns                                                                         |
| ------------------ | ----------------- | ---------------------------------------------------------------------------- |
| **Presentation**   | `api/`            | HTTP, DTOs, composition root ([ADR-0025](../adr/0025-presentation-layer.md)) |
| **Application**    | `application/`    | Use cases, commands, queries, DTOs                                           |
| **Domain**         | `domain/`         | Entities, VOs, events, services, **ports**                                   |
| **Infrastructure** | `infrastructure/` | Adapters, repositories, external integrations                                |

**Dependency rule (mandatory):**

```
Presentation (api/) → Application → Domain ← Infrastructure
```

### Layer documentation

| Layer          | Document                                                                                 | Owner                |
| -------------- | ---------------------------------------------------------------------------------------- | -------------------- |
| Presentation   | [API Architecture](architecture/API_ARCHITECTURE.md)                                     | API / platform team  |
| Application    | [Application Architecture](architecture/APPLICATION_ARCHITECTURE.md)                     | Application team     |
| Domain         | [Domain Architecture](architecture/DOMAIN_ARCHITECTURE.md)                               | Domain team          |
| Infrastructure | [Infrastructure Architecture](architecture/INFRASTRUCTURE_ARCHITECTURE.md)               | Infrastructure team  |
| Shared Kernel  | [PE AI Core Runtime Architecture](architecture/PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01 | Active — KRN01–KRN10 |

Read order: Domain → Application → Infrastructure → API ([Architecture Index](architecture/README.md)).

---

## 10. Approved Structure

### Bounded context module

```
{module}/
├── domain/           # entities, value_objects, events, services, ports/
├── application/      # use_cases, commands, queries, dto/, services/
├── infrastructure/   # repositories, adapters, persistence
└── api/              # Presentation Layer (where HTTP applies)
```

### Shared kernel (target)

```
shared/
├── domain/           # Branded types, errors, events base
├── application/      # Shared abstractions (when needed)
└── infrastructure/   # Shared infra (when needed)
```

Per [ADR-0020](../adr/0020-shared-kernel-layer-structure.md). Legacy paths (`shared/di/`, `shared/typing/`) migrate to `bootstrap/` per [ADR-0022](../adr/0022-bootstrap-composition-root.md).

### Top-level `src/` containers

| Path                                           | Role                                                             |
| ---------------------------------------------- | ---------------------------------------------------------------- |
| `atlas/`                                       | ATLAS engine bounded contexts                                    |
| `design_critic/`, `nexus/`, `orion/`, `lumen/` | Cognitive / execution engines                                    |
| `ai_gateway/`                                  | Shared AI infrastructure                                         |
| `shared/`                                      | Shared kernel                                                    |
| `platform/`                                    | Platform Services (**pending rename** to `studio/` per ADR-0019) |

Authoritative folder map: [C4 Level 4](c4/04-code-organization.md).

### Port placement

All repository and outbound port interfaces: **`{module}/domain/ports/`** ([ADR-0027](../adr/0027-repository-port-placement.md)).

---

## 11. Forbidden Packages

The following must **never** be created:

| Forbidden                                                            | Rationale                                            |
| -------------------------------------------------------------------- | ---------------------------------------------------- |
| `shared/utils/`, `shared/common/`, `shared/helpers/`, `shared/misc/` | [ADR-0024](../adr/0024-remove-shared-utils.md)       |
| `shared/contracts/` and all subpackages                              | [ADR-0026](../adr/0026-no-shared-contracts-layer.md) |
| Root-level `common/`, `helpers/`, `misc/`                            | Generic dump packages                                |

Every reusable module belongs to an explicit layer or bounded context. Relocation guidance: [ADR-0024](../adr/0024-remove-shared-utils.md).

---

## 12. Quality Gates

Before merge:

```bash
make ci    # ruff + mypy + pytest (142 tests) + import-linter
```

**Testing strategy:** [testing/TESTING_STRATEGY.md](testing/TESTING_STRATEGY.md) — official test types, pipeline, coverage, Definition of Done.

**Test matrix:** [testing/TEST_MATRIX.md](testing/TEST_MATRIX.md) — definitive Component × Test matrix (40 components).

**Quality Gates (official registry):** [governance/QUALITY_GATES_REGISTRY.md](governance/QUALITY_GATES_REGISTRY.md) — **25 gates**; mandatory for every PR approval.

| Gate                | Status                                                                        |
| ------------------- | ----------------------------------------------------------------------------- |
| `make ci`           | **Active** — required every merge                                             |
| `make docs-check`   | **Active (Phase 1)** — local + sprint close; optional CI warning              |
| `make architecture` | **Planned** — [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) |

---

## 13. Sprint Gates

| Gate                    | Document                                                                                                                                                                        | Status                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| Sprint 0 foundation     | [SPRINT_0_VALIDATION.md](SPRINT_0_VALIDATION.md)                                                                                                                                | Complete (historical baseline) |
| Sprint 1 authorization  | [IMPLEMENTATION_READINESS_REPORT.md](IMPLEMENTATION_READINESS_REPORT.md) (v4.0 — historical gate + reconciled status; [Final Report](IMPLEMENTATION_READINESS_FINAL_REPORT.md)) | Approved (historical)          |
| **Sprint 1.4 delivery** | [SPRINT_1.4_VALIDATION.md](SPRINT_1.4_VALIDATION.md)                                                                                                                            | **Complete — current**         |
| Layer documentation     | [Architecture Index](architecture/README.md)                                                                                                                                    | Complete                       |
| ADR registry            | [ADR Index](../adr/README.md)                                                                                                                                                   | 0001–0027 continuous           |

**Note:** ADRs 0019–0023 record accepted Sprint 0 structural decisions; **Implementação is pending** for several (studio rename, bootstrap, architecture tests). Sprint validation reports describe code truth, not checklist aspirations.

---

## 14. Document History

| Version | Date       | Changes                                                                                                                           |
| ------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------- |
| 1.0     | 2026-07-22 | Initial governance; ADR-0024                                                                                                      |
| 1.1     | 2026-07-22 | Sprint 1.4 gates                                                                                                                  |
| 2.0     | 2026-07-22 | Official governance authority — hierarchy, ownership, workflows; removed `shared/contracts/`; aligned with ADR registry 0001–0027 |
| 2.1     | 2026-07-22 | Documentation Freshness Phase 1 — link DOCUMENTATION_GOVERNANCE; `make docs-check` gate                                           |
| 2.2     | 2026-07-23 | Official Code Review Process — [governance/CODE_REVIEW_PROCESS.md](governance/CODE_REVIEW_PROCESS.md); PR/review templates        |
| 2.3     | 2026-07-23 | Link [Engineering Manual](ENGINEERING_MANUAL.md) — official engineering standard                                                  |
| 2.4     | 2026-07-23 | Link [Master Engineering Program](MASTER_PROGRAM.md) — Architecture v1.2 frozen; official execution authority                     |
| 2.5     | 2026-07-23 | Link [QUALITY_GATES_REGISTRY](governance/QUALITY_GATES_REGISTRY.md) — 25 mandatory PR gates                                       |
| 2.6     | 2026-07-23 | Link [ENGINEERING_OS](ENGINEERING_OS.md) — Engineering Constitution; hierarchy priority 2                                         |
| 2.7     | 2026-07-23 | Link [EDR_STANDARD](governance/EDR_STANDARD.md) + [EDRs](../edr/README.md) — Engineering Decision Records                         |
| 2.8     | 2026-07-23 | Link [ENGINEERING_GOLDEN_RULES](ENGINEERING_GOLDEN_RULES.md) — Charter of Principles; hierarchy priority 3                        |
| 2.9     | 2026-07-23 | [Executive Directive 001](directives/EXECUTIVE_DIRECTIVE_001.md) — Implementation phase authorized; hierarchy priority 2          |
| 2.10    | 2026-07-23 | Monorepo Architecture — DEV01-PEAI-2026 in documentation hierarchy                                                                |
| 2.11    | 2026-07-23 | Core SDK Architecture — DEV02-PEAI-2026 in documentation hierarchy                                                                |
| 2.12    | 2026-07-23 | Runtime Architecture — DEV03-PEAI-2026 in documentation hierarchy                                                                 |
| 2.13    | 2026-07-23 | Rhino Plugin Architecture — DEV04-PEAI-2026 in documentation hierarchy                                                            |
| 2.14    | 2026-07-23 | Rhino Observer Architecture — DEV05-PEAI-2026 in documentation hierarchy                                                          |
| 2.15    | 2026-07-23 | Rhino Command Engine Architecture — DEV06-PEAI-2026 in documentation hierarchy                                                    |
| 2.16    | 2026-07-23 | Rhino Context Synchronization Architecture — DEV07-PEAI-2026 in documentation hierarchy                                           |
| 2.17    | 2026-07-23 | Grasshopper Platform Architecture — DEV08-PEAI-2026 in documentation hierarchy                                                    |
| 2.18    | 2026-07-23 | Grasshopper Definition Model — DEV09-PEAI-2026 in documentation hierarchy                                                         |
| 2.19    | 2026-07-23 | Parametric Semantic Graph Architecture — DEV10-PEAI-2026 in documentation hierarchy                                               |
| 2.20    | 2026-07-23 | Grasshopper Definition Lifecycle Architecture — DEV11-PEAI-2026 in documentation hierarchy                                        |
| 2.21    | 2026-07-23 | Grasshopper Execution Model Architecture — DEV12-PEAI-2026 in documentation hierarchy                                             |
| 2.22    | 2026-07-23 | Parametric Component Model Architecture — DEV13-PEAI-2026 in documentation hierarchy                                              |
| 2.23    | 2026-07-23 | Grasshopper Observer Architecture — DEV14-PEAI-2026 in documentation hierarchy                                                    |
| 2.24    | 2026-07-23 | Grasshopper Context Synchronization Architecture — DEV15-PEAI-2026 in documentation hierarchy                                     |
| 2.25    | 2026-07-23 | Grasshopper Command Engine Architecture — DEV16-PEAI-2026 in documentation hierarchy                                              |
| 2.26    | 2026-07-23 | Grasshopper Generation Engine Architecture — DEV17-PEAI-2026 in documentation hierarchy                                           |
| 2.27    | 2026-07-23 | Grasshopper Analysis Engine Architecture — DEV18-PEAI-2026 in documentation hierarchy                                             |
| 2.28    | 2026-07-23 | Grasshopper Debug Engine Architecture — DEV19-PEAI-2026 in documentation hierarchy                                                |
| 2.29    | 2026-07-23 | Intent Orchestration Architecture — DEV20-PEAI-2026 in documentation hierarchy                                                    |
| 2.30    | 2026-07-23 | Planning Architecture — DEV21-PEAI-2026 in documentation hierarchy                                                                |
| 2.31    | 2026-07-23 | Task Execution Architecture — DEV22-PEAI-2026 in documentation hierarchy                                                          |
| 2.32    | 2026-07-23 | Agent Coordination Architecture — DEV23-PEAI-2026 in documentation hierarchy                                                      |
| 2.33    | 2026-07-23 | Tool Invocation Architecture — DEV24-PEAI-2026 in documentation hierarchy                                                         |
| 2.34    | 2026-07-23 | Multi-Agent Collaboration Architecture — DEV25-PEAI-2026 in documentation hierarchy                                               |
| 2.35    | 2026-07-23 | Workflow Architecture — DEV26-PEAI-2026 in documentation hierarchy                                                                |
| 2.36    | 2026-07-23 | Session Architecture — DEV27-PEAI-2026 in documentation hierarchy                                                                 |
| 2.37    | 2026-07-23 | Conversation Architecture — DEV28-PEAI-2026 in documentation hierarchy                                                            |
| 2.38    | 2026-07-23 | Human Interaction Architecture — DEV29-PEAI-2026 in documentation hierarchy                                                       |
| 2.39    | 2026-07-23 | Architecture Baseline & Governance — DEV30-PEAI-2026 in documentation hierarchy                                                   |
| 3.24    | 2026-07-23 | Developer Bootstrap — BOOT00-PEAI-2026 in hierarchy                                                                               |
| 3.23    | 2026-07-23 | Program Management PGM01–PGM08 — executive tracking in hierarchy                                                                  |
| 3.22    | 2026-07-23 | Architecture Freeze ADRs ADR0001–0005 · RFC0001–0004 change control                                                               |
| 3.21    | 2026-07-23 | Execution Sprints SPR01–SPR10 — MVP roadmap in hierarchy                                                                          |
| 3.20    | 2026-07-23 | Engineering Blueprint — ENG02-PEAI-2026 added; Repository Architecture renumbered to ENG13-PEAI-2026                              |
| 3.19    | 2026-07-23 | Validation Execution Engine Architecture — AUT13-PEAI-2026 in hierarchy                                                           |
| 3.18    | 2026-07-23 | BIM Coordination Engine Architecture — AUT12-PEAI-2026 in hierarchy                                                               |
| 3.17    | 2026-07-23 | Document Generation Engine Architecture — AUT11-PEAI-2026 in hierarchy                                                            |
| 3.16    | 2026-07-23 | Render Pipeline Engine Architecture — AUT10-PEAI-2026 in hierarchy                                                                |
| 3.15    | 2026-07-23 | 3ds Max Execution Engine Architecture — AUT09-PEAI-2026 in hierarchy                                                              |
| 3.14    | 2026-07-23 | AutoCAD Execution Engine Architecture — AUT08-PEAI-2026 in hierarchy                                                              |
| 3.13    | 2026-07-23 | QGIS Execution Engine Architecture — AUT07-PEAI-2026 in hierarchy                                                                 |
| 3.12    | 2026-07-23 | Revit Execution Engine Architecture — AUT06-PEAI-2026 in hierarchy                                                                |
| 3.11    | 2026-07-23 | Grasshopper Execution Engine Architecture — AUT15-PEAI-2026 in hierarchy                                                          |
| 3.10    | 2026-07-23 | Rhino Execution Engine Architecture — AUT14-PEAI-2026 in hierarchy                                                                |
| 3.09    | 2026-07-23 | Long-Term Memory Architecture — MEM10-PEAI-2026 in hierarchy                                                                      |
| 3.08    | 2026-07-23 | Memory Optimization Engine Architecture — MEM09-PEAI-2026 in hierarchy                                                            |
| 3.07    | 2026-07-23 | Retrieval Engine Architecture — MEM08-PEAI-2026 in hierarchy                                                                      |
| 3.06    | 2026-07-23 | Embedding Engine Architecture — MEM07-PEAI-2026 in hierarchy                                                                      |
| 3.05    | 2026-07-23 | Version Graph Engine Architecture — MEM06-PEAI-2026 in hierarchy                                                                  |
| 3.04    | 2026-07-23 | Semantic Search Engine Architecture — MEM05-PEAI-2026 in hierarchy                                                                |
| 3.03    | 2026-07-23 | Design History Engine Architecture — MEM04-PEAI-2026 in hierarchy                                                                 |
| 3.02    | 2026-07-23 | Client Memory Engine Architecture — MEM03-PEAI-2026 in hierarchy                                                                  |
| 3.01    | 2026-07-23 | Knowledge Memory Engine Architecture — MEM02-PEAI-2026 in hierarchy                                                               |
| 3.00    | 2026-07-23 | Project Memory Architecture — MEM01-PEAI-2026 in hierarchy                                                                        |
| 2.99    | 2026-07-23 | Plugin Manager Kernel Architecture — KRN10-PEAI-2026 in hierarchy                                                                 |
| 2.98    | 2026-07-23 | Capability Registry Kernel Architecture — KRN09-PEAI-2026 in hierarchy                                                            |
| 2.97    | 2026-07-23 | Context Kernel Architecture — KRN08-PEAI-2026 in hierarchy                                                                        |
| 2.96    | 2026-07-23 | Dependency Resolver Kernel Architecture — KRN07-PEAI-2026 in hierarchy                                                            |
| 2.95    | 2026-07-23 | Task Scheduler Kernel Architecture — KRN06-PEAI-2026 in hierarchy                                                                 |
| 2.94    | 2026-07-23 | State Machine Kernel Architecture — KRN05-PEAI-2026 in hierarchy                                                                  |
| 2.93    | 2026-07-23 | Execution Graph Kernel Architecture — KRN04-PEAI-2026 in hierarchy                                                                |
| 2.92    | 2026-07-23 | Workflow Kernel Architecture — KRN03-PEAI-2026 in hierarchy                                                                       |
| 2.91    | 2026-07-23 | Agent Orchestrator Kernel Architecture — KRN02-PEAI-2026 in hierarchy                                                             |
| 2.90    | 2026-07-23 | PE AI Core Runtime Architecture — KRN01-PEAI-2026 in hierarchy                                                                    |
| 2.89    | 2026-07-23 | Architectural Intent Language renumbered — DEC08-PEAI-2026 · hierarchy #91                                                        |
| 2.88    | 2026-07-23 | Capability Routing renumbered — DEC07-PEAI-2026 · hierarchy #90                                                                   |
| 2.87    | 2026-07-23 | Explainability Engine Architecture — DEC06-PEAI-2026 in hierarchy                                                                 |
| 2.86    | 2026-07-23 | Optimization Engine Architecture — DEC05-PEAI-2026 in hierarchy                                                                   |
| 2.85    | 2026-07-23 | Architectural Constraint Engine Architecture — DEC04-PEAI-2026 in hierarchy                                                       |
| 2.83    | 2026-07-23 | Multi-Criteria Evaluation Engine Architecture — DEC03-PEAI-2026 in hierarchy                                                      |
| 2.82    | 2026-07-23 | Architectural Decision Engine Architecture — DEC02-PEAI-2026 in hierarchy                                                         |
| 2.84    | 2026-07-23 | Architectural Style Intelligence Architecture — DES06-PEAI-2026 in hierarchy                                                      |
| 2.83    | 2026-07-23 | Site Planning Intelligence Architecture — DES03-PEAI-2026 in hierarchy                                                            |
| 2.82    | 2026-07-23 | Computational Design Intelligence Architecture — DES02-PEAI-2026 in hierarchy                                                     |
| 2.81    | 2026-07-23 | Architectural Design Intelligence Architecture — DES01-PEAI-2026 in hierarchy                                                     |
| 2.80    | 2026-07-23 | Regulatory Intelligence Architecture — INT05-PEAI-2026 in hierarchy                                                               |
| 2.79    | 2026-07-23 | Climate Intelligence Architecture — INT04-PEAI-2026 in hierarchy                                                                  |
| 2.78    | 2026-07-23 | Solar Intelligence Architecture — INT03-PEAI-2026 in hierarchy                                                                    |
| 2.77    | 2026-07-23 | Terrain Intelligence Architecture — INT02-PEAI-2026 in hierarchy                                                                  |
| 2.76    | 2026-07-23 | Architecture Intelligence Architecture — INT01-PEAI-2026 in hierarchy                                                             |
| 2.75    | 2026-07-23 | Architectural Intent Language Architecture — DEC03-PEAI-2026 in hierarchy                                                         |
| 2.74    | 2026-07-23 | Capability Routing Architecture — DEC02-PEAI-2026 in hierarchy                                                                    |
| 2.73    | 2026-07-23 | Decision Intelligence Architecture — DEC01-PEAI-2026 in hierarchy                                                                 |
| 2.72    | 2026-07-23 | Software Orchestrator Architecture — AUT15-PEAI-2026 in hierarchy                                                                 |
| 2.71    | 2026-07-23 | OpenAI Cognitive Runtime Architecture — AUT14-PEAI-2026 in hierarchy                                                              |
| 2.70    | 2026-07-23 | Grasshopper Autonomous Agent Architecture — AUT03-PEAI-2026 in hierarchy                                                          |
| 2.69    | 2026-07-23 | Rhino Autonomous Agent Architecture — AUT02-PEAI-2026 in hierarchy                                                                |
| 2.68    | 2026-07-23 | Autonomous Execution Architecture — AUT01-PEAI-2026 in hierarchy                                                                  |
| 2.67    | 2026-07-23 | Briefing Intelligence Architecture — DOC01-PEAI-2026 in hierarchy                                                                 |
| 2.66    | 2026-07-23 | Human Interaction Engine Implementation Architecture — IMP13-PEAI-2026 in hierarchy                                               |
| 2.65    | 2026-07-23 | Conversation Engine Implementation Architecture — IMP12-PEAI-2026 in hierarchy                                                    |
| 2.64    | 2026-07-23 | Session Engine Implementation Architecture — IMP11-PEAI-2026 in hierarchy                                                         |
| 2.63    | 2026-07-23 | Tool Invocation Engine Implementation Architecture — IMP10-PEAI-2026 in hierarchy                                                 |
| 2.62    | 2026-07-23 | Agent Coordination Engine Implementation Architecture — IMP09-PEAI-2026 in hierarchy                                              |
| 2.61    | 2026-07-23 | Task Execution Engine Implementation Architecture — IMP08-PEAI-2026 in hierarchy                                                  |
| 2.60    | 2026-07-23 | Planning Engine Implementation Architecture — IMP07-PEAI-2026 in hierarchy                                                        |
| 2.59    | 2026-07-23 | Workflow Engine Implementation Architecture — IMP06-PEAI-2026 in hierarchy                                                        |
| 2.58    | 2026-07-23 | Intent Engine Implementation Architecture — IMP05-PEAI-2026 in hierarchy                                                          |
| 2.57    | 2026-07-23 | Knowledge Engine Implementation Architecture — IMP04-PEAI-2026 in hierarchy                                                       |
| 2.56    | 2026-07-23 | Memory Engine Implementation Architecture — IMP03-PEAI-2026 in hierarchy                                                          |
| 2.55    | 2026-07-23 | Runtime Implementation Architecture — IMP02-PEAI-2026 in hierarchy                                                                |
| 2.54    | 2026-07-23 | Core SDK Implementation Architecture — IMP01-PEAI-2026 in hierarchy                                                               |
| 2.53    | 2026-07-23 | Developer Experience Architecture — ENG12-PEAI-2026 in hierarchy                                                                  |
| 2.52    | 2026-07-23 | Performance Engineering Architecture — ENG11-PEAI-2026 in hierarchy                                                               |
| 2.51    | 2026-07-23 | Observability Architecture — ENG10-PEAI-2026 in hierarchy                                                                         |
| 2.50    | 2026-07-23 | Security Architecture — ENG09-PEAI-2026 in hierarchy                                                                              |
| 2.49    | 2026-07-23 | Release Engineering Architecture — ENG08-PEAI-2026 in hierarchy                                                                   |
| 2.48    | 2026-07-23 | Testing Architecture — ENG07-PEAI-2026 in hierarchy                                                                               |
| 2.47    | 2026-07-23 | Quality Assurance Architecture — ENG06-PEAI-2026 in hierarchy                                                                     |
| 2.46    | 2026-07-23 | Dependency Architecture — ENG05-PEAI-2026 in hierarchy                                                                            |
| 2.45    | 2026-07-23 | Build & Workspace Architecture — ENG04-PEAI-2026 in hierarchy                                                                     |
| 2.44    | 2026-07-23 | Package Architecture — ENG03-PEAI-2026 in hierarchy                                                                               |
| 2.43    | 2026-07-23 | Repository Architecture — ENG13-PEAI-2026 in hierarchy                                                                            |
| 2.42    | 2026-07-23 | Engineering Governance Architecture — ENG01-PEAI-2026 in hierarchy                                                                |
| 2.41    | 2026-07-23 | Architecture Conformance Report — AR01-CR-2026 Certified in hierarchy                                                             |
| 2.40    | 2026-07-23 | Architecture Release 1.0 — AR01-PEAI-2026 in documentation hierarchy                                                              |
