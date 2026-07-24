# PE AI Studio — Development Guide

**Current sprint:** 2 — Project Brain persistence layer complete  
**Status:** Domain, application, infrastructure (InMemory + SQLite + PostgreSQL), and API implemented for Project Brain; 173 tests (172 passing, 1 skipped)

**Engineering standard:** [Engineering Manual](docs/ENGINEERING_MANUAL.md) — Git flow, DoR/DoD, checklists, quality gates.

**Developer Experience:** [Developer Experience Architecture](docs/engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) — ENG12-PEAI-2026 — official onboarding, CLI, templates, and IDE integration (this guide is the Sprint 2 operational playbook).

**Core SDK Implementation:** [Core SDK Implementation Architecture](docs/implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) — IMP01-PEAI-2026 — executable Core SDK foundation (DI · lifecycle · plugins).

**Runtime Implementation:** [Runtime Implementation Architecture](docs/implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) — IMP02-PEAI-2026 — official execution host (bootstrap · lifecycle · health · recovery).

**Memory Engine Implementation:** [Memory Engine Implementation Architecture](docs/implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP03-PEAI-2026 — official cognitive memory subsystem (store · index · providers · snapshots).

**Knowledge Engine Implementation:** [Knowledge Engine Implementation Architecture](docs/implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP04-PEAI-2026 — official cognitive knowledge subsystem (graph · query · inference · providers).

**Intent Engine Implementation:** [Intent Engine Implementation Architecture](docs/implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP05-PEAI-2026 — official intent interpretation subsystem (parse · classify · resolve · validate · confidence).

**Workflow Engine Implementation:** [Workflow Engine Implementation Architecture](docs/implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP06-PEAI-2026 — official workflow composition subsystem (builder · templates · validate · publish).

**Planning Engine Implementation:** [Planning Engine Implementation Architecture](docs/implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP07-PEAI-2026 — official planning subsystem (plan · dependencies · optimize · execution readiness).

**Task Execution Engine Implementation:** [Task Execution Engine Implementation Architecture](docs/implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP08-PEAI-2026 — official task execution subsystem (scheduler · queue · checkpoint · retry · rollback).

**Agent Coordination Engine Implementation:** [Agent Coordination Engine Implementation Architecture](docs/implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP09-PEAI-2026 — official agent coordination subsystem (registry · dispatch · sync · health · audit).

**Tool Invocation Engine Implementation:** [Tool Invocation Engine Implementation Architecture](docs/implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP10-PEAI-2026 — official tool invocation subsystem (registry · invoke · sandbox · normalize · audit).

**Session Engine Implementation:** [Session Engine Implementation Architecture](docs/implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP11-PEAI-2026 — official session subsystem (lifecycle · context · state · recovery · audit).

**Conversation Engine Implementation:** [Conversation Engine Implementation Architecture](docs/implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP12-PEAI-2026 — official conversation subsystem (messages · turns · history · continuity · audit).

**Human Interaction Engine Implementation:** [Human Interaction Engine Implementation Architecture](docs/implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP13-PEAI-2026 — official human interaction subsystem (channels · input · output · accessibility · audit).

**Briefing Intelligence:** [Briefing Intelligence Architecture](docs/architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md) — DOC01-PEAI-2026 — maximum authority on briefing comprehension (pipeline cognitivo · inferência · perguntas · estratégia · riscos · oportunidades).

**Autonomous Execution:** [Autonomous Execution Architecture](docs/architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md) — AUT01-PEAI-2026 — maximum authority on autonomous execution (digital architect workflow · states · rollback · audit · security).

**Rhino Autonomous Agent:** [Rhino Autonomous Agent Architecture](docs/architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) — AUT02-PEAI-2026 — maximum authority on Rhino autonomous agent (AUT-RH · session · layers · geometry · validation · recovery).

**Grasshopper Autonomous Agent:** [Grasshopper Autonomous Agent Architecture](docs/architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) — AUT03-PEAI-2026 — maximum authority on Grasshopper autonomous agent (AUT-GH · component graph · execution · graph repair · generative design).

**Rhino Execution Engine:** [Rhino Execution Engine Architecture](docs/architecture/RHINO_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT04-PEAI-2026.

**Grasshopper Execution Engine:** [Grasshopper Execution Engine Architecture](docs/architecture/GRASSHOPPER_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT05-PEAI-2026.

**Revit Execution Engine:** [Revit Execution Engine Architecture](docs/architecture/REVIT_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT06-PEAI-2026.

**QGIS Execution Engine:** [QGIS Execution Engine Architecture](docs/architecture/QGIS_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT07-PEAI-2026.

**AutoCAD Execution Engine:** [AutoCAD Execution Engine Architecture](docs/architecture/AUTOCAD_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT08-PEAI-2026.

**3ds Max Execution Engine:** [3ds Max Execution Engine Architecture](docs/architecture/THREEDS_MAX_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT09-PEAI-2026.

**Render Pipeline Engine:** [Render Pipeline Engine Architecture](docs/architecture/RENDER_PIPELINE_ENGINE_ARCHITECTURE.md) — AUT10-PEAI-2026.

**Document Generation Engine:** [Document Generation Engine Architecture](docs/architecture/DOCUMENT_GENERATION_ENGINE_ARCHITECTURE.md) — AUT11-PEAI-2026.

**BIM Coordination Engine:** [BIM Coordination Engine Architecture](docs/architecture/BIM_COORDINATION_ENGINE_ARCHITECTURE.md) — AUT12-PEAI-2026.

**Validation Execution Engine:** [Validation Execution Engine Architecture](docs/architecture/VALIDATION_EXECUTION_ENGINE_ARCHITECTURE.md) — AUT13-PEAI-2026.

**OpenAI Cognitive Runtime:** [OpenAI Cognitive Runtime Architecture](docs/architecture/OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) — AUT14-PEAI-2026 — maximum authority on OpenAI Responses API integration (GPT reasons · PE AI Studio executes).

**Software Orchestrator:** [Software Orchestrator Architecture](docs/architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) — AUT15-PEAI-2026 — maximum authority on multi-software orchestration (Rhino → GH → render → creative → BIM → documentation pipelines).

**Decision Intelligence:** [Decision Intelligence Architecture](docs/architecture/DECISION_INTELLIGENCE_ARCHITECTURE.md) — DEC01-PEAI-2026 — maximum authority on cognitive decision-making (criteria · trade-offs · MCDA · confidence · risk · decision trace · handoff AUT).

**Architectural Decision Engine:** [Architectural Decision Engine Architecture](docs/architecture/ARCHITECTURAL_DECISION_ENGINE_ARCHITECTURE.md) — DEC02-PEAI-2026 — POST-IT 03 · 05 · 12 (architectural solution selection · ADR-ARCH).

**Multi-Criteria Evaluation:** [Multi-Criteria Evaluation Engine Architecture](docs/architecture/MULTI_CRITERIA_EVALUATION_ENGINE_ARCHITECTURE.md) — DEC03-PEAI-2026 — AHP · weighted score · Pareto · sensitivity.

**Architectural Constraint Engine:** [Architectural Constraint Engine Architecture](docs/architecture/ARCHITECTURAL_CONSTRAINT_ENGINE_ARCHITECTURE.md) — DEC04-PEAI-2026 — constraint graph · conflict resolution · propagation.

**Optimization Engine:** [Optimization Engine Architecture](docs/architecture/OPTIMIZATION_ENGINE_ARCHITECTURE.md) — DEC05-PEAI-2026 — Galapagos · Wallacei · NSGA-II · multi-objective fitness.

**Explainability Engine:** [Explainability Engine Architecture](docs/architecture/EXPLAINABILITY_ENGINE_ARCHITECTURE.md) — DEC06-PEAI-2026 — reason chain · audit trail · decision justification.

**Capability Routing:** [Capability Routing Architecture](docs/architecture/CAPABILITY_ROUTING_ARCHITECTURE.md) — DEC07-PEAI-2026 — maximum authority on agent · tool · software routing (registry · skill matching · pipeline assembly · cost · fallback · AUT15 handoff).

**Architectural Intent Language:** [Architectural Intent Language Architecture](docs/architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) — DEC08-PEAI-2026 — maximum authority on AIL (platform-neutral · model-neutral intent representation · reasoning ↔ execution contract).

**Architecture Intelligence:** [Architecture Intelligence Architecture](docs/architecture/ARCHITECTURE_INTELLIGENCE_ARCHITECTURE.md) — INT01-PEAI-2026 — POST-IT 05.

**Terrain Intelligence:** [Terrain Intelligence Architecture](docs/architecture/TERRAIN_INTELLIGENCE_ARCHITECTURE.md) — INT02-PEAI-2026 — POST-IT 06 (topography · MDT · GIS · hydrology).

**Solar Intelligence:** [Solar Intelligence Architecture](docs/architecture/SOLAR_INTELLIGENCE_ARCHITECTURE.md) — INT03-PEAI-2026 — POST-IT 07 (insolation · shading · heliodon).

**Climate Intelligence:** [Climate Intelligence Architecture](docs/architecture/CLIMATE_INTELLIGENCE_ARCHITECTURE.md) — INT04-PEAI-2026 — POST-IT 08 (bioclimatic · comfort · passive strategies).

**Regulatory Intelligence:** [Regulatory Intelligence Architecture](docs/architecture/REGULATORY_INTELLIGENCE_ARCHITECTURE.md) — INT05-PEAI-2026 — POST-IT 09 (norms · jurisdictions · compliance catalog).

**Architectural Design Intelligence:** [Architectural Design Intelligence Architecture](docs/architecture/ARCHITECTURAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) — DES01-PEAI-2026 — POST-IT 05 · 12 (design process F01–F17 · levantamento → execução).

**Computational Design Intelligence:** [Computational Design Intelligence Architecture](docs/architecture/COMPUTATIONAL_DESIGN_INTELLIGENCE_ARCHITECTURE.md) — DES02-PEAI-2026 — POST-IT 04 · 11 (Grasshopper · parametric · generative pipelines).

**Site Planning Intelligence:** [Site Planning Intelligence Architecture](docs/architecture/SITE_PLANNING_INTELLIGENCE_ARCHITECTURE.md) — DES03-PEAI-2026 — unifies INT02–INT05 (implantation · optimization · validation).

**Architectural Style Intelligence:** [Architectural Style Intelligence Architecture](docs/architecture/ARCHITECTURAL_STYLE_INTELLIGENCE_ARCHITECTURE.md) — DES06-PEAI-2026 — style principles · formal vocabulary · anti-copy governance.

**PE AI Core Runtime:** [PE AI Core Runtime Architecture](docs/architecture/PE_AI_CORE_RUNTIME_ARCHITECTURE.md) — KRN01-PEAI-2026 — POST-IT 02 · 03 · 11 · 12 (kernel · boot · DI · event bus · no architectural knowledge).

**Kernel stack:** KRN02 Agent Orchestrator · KRN03 Workflow · KRN04 Execution Graph · KRN05 State Machine · KRN06 Task Scheduler · KRN07 Dependency Resolver · KRN08 Context · KRN09 Capability Registry · KRN10 Plugin Manager — see [Architecture Index](docs/architecture/README.md).

**Project Memory:** [Project Memory Architecture](docs/architecture/PROJECT_MEMORY_ARCHITECTURE.md) — MEM01-PEAI-2026 — POST-IT 10 · 11 · 12 (hierarchy Client→Histórico · project graph · snapshots).

**Memory engines:** MEM02 Knowledge · MEM03 Client · MEM04 Design History · MEM05 Semantic Search · MEM06 Version Graph · MEM07 Embedding · MEM08 Retrieval · MEM09 Optimization · MEM10 Long-Term — see [Memory Architecture](docs/architecture/MEMORY_ARCHITECTURE.md) (MA) for cognitive umbrella.

**Code organization:** [Monorepo Architecture](docs/development/MONOREPO_ARCHITECTURE.md) — DEV01-PEAI-2026 — official repository, packages, apps, SDK structure.

**Core SDK:** [Core SDK Architecture](docs/development/CORE_SDK_ARCHITECTURE.md) — DEV02-PEAI-2026 — platform-independent cognitive implementation nucleus.

**Runtime:** [Runtime Architecture](docs/development/RUNTIME_ARCHITECTURE.md) — DEV03-PEAI-2026 — execution host for Core SDK (operational PAOS).

**Rhino Plugin:** [Rhino Plugin Architecture](docs/development/RHINO_PLUGIN_ARCHITECTURE.md) — DEV04-PEAI-2026 — native Rhino presentation layer (thin client).

**Rhino Observer:** [Rhino Observer Architecture](docs/development/RHINO_OBSERVER_ARCHITECTURE.md) — DEV05-PEAI-2026 — CAD sensory layer.

**Rhino Command Engine:** [Rhino Command Engine Architecture](docs/development/RHINO_COMMAND_ENGINE_ARCHITECTURE.md) — DEV06-PEAI-2026 — CAD motor layer, transactions.

**Context Synchronization:** [Rhino Context Synchronization Architecture](docs/development/RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) — DEV07-PEAI-2026 — CAD ↔ cognitive context bridge.

**Grasshopper Platform:** [Grasshopper Platform Architecture](docs/development/GRASSHOPPER_PLATFORM_ARCHITECTURE.md) — DEV08-PEAI-2026 — second native platform.

**Definition Model:** [Grasshopper Definition Model](docs/development/GRASSHOPPER_DEFINITION_MODEL.md) — DEV09-PEAI-2026 — canonical parametric graph schema (GDM).

**Parametric Semantic Graph:** [Parametric Semantic Graph Architecture](docs/development/PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) — DEV10-PEAI-2026 — PSG semantic layer over GDM.

**Definition Lifecycle:** [Grasshopper Definition Lifecycle Architecture](docs/development/GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) — DEV11-PEAI-2026 — parametric definition state machine.

**Execution Model:** [Grasshopper Execution Model Architecture](docs/development/GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) — DEV12-PEAI-2026 — parametric graph execution.

**Parametric Component Model:** [Parametric Component Model Architecture](docs/development/PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) — DEV13-PEAI-2026 — PCM canonical components.

**Grasshopper Observer:** [Grasshopper Observer Architecture](docs/development/GRASSHOPPER_OBSERVER_ARCHITECTURE.md) — DEV14-PEAI-2026 — parametric sensory layer.

**Grasshopper Context Sync:** [Grasshopper Context Synchronization Architecture](docs/development/GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) — DEV15-PEAI-2026 — parametric context bridge.

**Grasshopper Command Engine:** [Grasshopper Command Engine Architecture](docs/development/GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) — DEV16-PEAI-2026 — parametric motor layer.

**Grasshopper Generation Engine:** [Grasshopper Generation Engine Architecture](docs/development/GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) — DEV17-PEAI-2026 — GDM · PCM · PSG synthesis.

**Grasshopper Analysis Engine:** [Grasshopper Analysis Engine Architecture](docs/development/GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) — DEV18-PEAI-2026 — GDM · PSG evaluation.

**Grasshopper Debug Engine:** [Grasshopper Debug Engine Architecture](docs/development/GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md) — DEV19-PEAI-2026 — parametric diagnosis.

**Intent Orchestration:** [Intent Orchestration Architecture](docs/development/INTENT_ORCHESTRATION_ARCHITECTURE.md) — DEV20-PEAI-2026 — user request → Execution Plan.

**Session:** [Session Architecture](docs/development/SESSION_ARCHITECTURE.md) — DEV27-PEAI-2026 — lifecycle · context · continuity.

**Conversation:** [Conversation Architecture](docs/development/CONVERSATION_ARCHITECTURE.md) — DEV28-PEAI-2026 — dialogue · messages · timeline.

**Human Interaction:** [Human Interaction Architecture](docs/development/HUMAN_INTERACTION_ARCHITECTURE.md) — DEV29-PEAI-2026 — input/output · channels · modalities.

**Architecture Baseline:** [Architecture Baseline & Governance](docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md) — DEV30-PEAI-2026 — normative reference · contracts · conformance.

**Architecture Release 1.0:** [Architecture Release](releases/v1.0/ARCHITECTURE_RELEASE.md) — AR01-PEAI-2026 — official stable release. **Conformance:** [Conformance Report](releases/v1.0/CONFORMANCE_REPORT.md) — Certified. **Engineering Governance:** [Engineering Governance Architecture](docs/engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) — ENG01-PEAI-2026. **Blueprint:** [Engineering Blueprint](docs/engineering/ENGINEERING_BLUEPRINT.md) — ENG02-PEAI-2026. **Execution Sprints:** [Execution Sprints Index](docs/sprints/EXECUTION_SPRINTS.md) — SPR01–SPR10 (Foundation → MVP 1.0). **Program Management:** [PGM Executive Tracking](docs/program/PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md) — PGM01–PGM08. **Developer Bootstrap:** [BOOT00 Developer Bootstrap](docs/bootstrap/BOOT_00_DEVELOPER_BOOTSTRAP.md) — empty repo → first executable (pre-SPR01). **Repository:** [Repository Architecture](docs/engineering/REPOSITORY_ARCHITECTURE.md) — ENG13-PEAI-2026. **Packages:** [Package Architecture](docs/engineering/PACKAGE_ARCHITECTURE.md) — ENG03-PEAI-2026. **Build:** [Build & Workspace Architecture](docs/engineering/BUILD_WORKSPACE_ARCHITECTURE.md) — ENG04-PEAI-2026. **Dependencies:** [Dependency Architecture](docs/engineering/DEPENDENCY_ARCHITECTURE.md) — ENG05-PEAI-2026. **Quality:** [Quality Assurance Architecture](docs/engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) — ENG06-PEAI-2026. **Testing:** [Testing Architecture](docs/engineering/TESTING_ARCHITECTURE.md) — ENG07-PEAI-2026. **Release:** [Release Engineering Architecture](docs/engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) — ENG08-PEAI-2026. **Security:** [Security Architecture](docs/engineering/SECURITY_ARCHITECTURE.md) — ENG09-PEAI-2026. **Observability:** [Observability Architecture](docs/engineering/OBSERVABILITY_ARCHITECTURE.md) — ENG10-PEAI-2026. **Performance:** [Performance Engineering Architecture](docs/engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) — ENG11-PEAI-2026. **Developer Experience:** [Developer Experience Architecture](docs/engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) — ENG12-PEAI-2026. **Core SDK Implementation:** [Core SDK Implementation Architecture](docs/implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) — IMP01-PEAI-2026. **Runtime Implementation:** [Runtime Implementation Architecture](docs/implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) — IMP02-PEAI-2026. **Memory Engine Implementation:** [Memory Engine Implementation Architecture](docs/implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP03-PEAI-2026. **Knowledge Engine Implementation:** [Knowledge Engine Implementation Architecture](docs/implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP04-PEAI-2026. **Intent Engine Implementation:** [Intent Engine Implementation Architecture](docs/implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP05-PEAI-2026. **Workflow Engine Implementation:** [Workflow Engine Implementation Architecture](docs/implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP06-PEAI-2026. **Planning Engine Implementation:** [Planning Engine Implementation Architecture](docs/implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP07-PEAI-2026. **Task Execution Engine Implementation:** [Task Execution Engine Implementation Architecture](docs/implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP08-PEAI-2026. **Agent Coordination Engine Implementation:** [Agent Coordination Engine Implementation Architecture](docs/implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP09-PEAI-2026. **Tool Invocation Engine Implementation:** [Tool Invocation Engine Implementation Architecture](docs/implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP10-PEAI-2026. **Session Engine Implementation:** [Session Engine Implementation Architecture](docs/implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP11-PEAI-2026. **Conversation Engine Implementation:** [Conversation Engine Implementation Architecture](docs/implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP12-PEAI-2026. **Human Interaction Engine Implementation:** [Human Interaction Engine Implementation Architecture](docs/implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) — IMP13-PEAI-2026. **Briefing Intelligence:** [Briefing Intelligence Architecture](docs/architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md) — DOC01-PEAI-2026. **Autonomous Execution:** [Autonomous Execution Architecture](docs/architecture/AUTONOMOUS_EXECUTION_ARCHITECTURE.md) — AUT01-PEAI-2026. **Rhino Autonomous Agent:** [Rhino Autonomous Agent Architecture](docs/architecture/RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) — AUT02-PEAI-2026. **Grasshopper Autonomous Agent:** [Grasshopper Autonomous Agent Architecture](docs/architecture/GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) — AUT03-PEAI-2026. **OpenAI Cognitive Runtime:** [OpenAI Cognitive Runtime Architecture](docs/architecture/OPENAI_COGNITIVE_RUNTIME_ARCHITECTURE.md) — AUT14-PEAI-2026. **Software Orchestrator:** [Software Orchestrator Architecture](docs/architecture/SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md) — AUT15-PEAI-2026.

**Architecture Inventory:** [Architecture Inventory](releases/v1.0/ARCHITECTURE_INVENTORY.md) — complete catalog — Release 1.0.

**Workflow:** [Workflow Architecture](docs/development/WORKFLOW_ARCHITECTURE.md) — DEV26-PEAI-2026 — process orchestration · checkpoints.

**Planning:** [Planning Architecture](docs/development/PLANNING_ARCHITECTURE.md) — DEV21-PEAI-2026 — Execution Plan → Execution Graph.

**Agent Coordination:** [Agent Coordination Architecture](docs/development/AGENT_COORDINATION_ARCHITECTURE.md) — DEV23-PEAI-2026 — task → agent assignment.

**Task Execution:** [Task Execution Architecture](docs/development/TASK_EXECUTION_ARCHITECTURE.md) — DEV22-PEAI-2026 — Execution Graph → operations.

**Tool Invocation:** [Tool Invocation Architecture](docs/development/TOOL_INVOCATION_ARCHITECTURE.md) — DEV24-PEAI-2026 — capability → tool call.

**Multi-Agent Collaboration:** [Multi-Agent Collaboration Architecture](docs/development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) — DEV25-PEAI-2026 — agent protocols · consensus.

**Program execution:** [Master Engineering Program](docs/MASTER_PROGRAM.md) — official plan v1.2→v2.0 (Architecture v1.2 frozen).

## Requirements

- Python 3.12+
- pip
- make (optional, recommended)

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
make install-dev
make pre-commit
```

## Testing

Full strategy: [Testing Strategy](docs/testing/TESTING_STRATEGY.md) — 18 test types, pipeline tiers, coverage policy.

| Command                                      | Description                                      |
| -------------------------------------------- | ------------------------------------------------ |
| `make test`                                  | Run pytest (173+ tests)                          |
| `pytest -m postgres`                         | PostgreSQL integration (requires `DATABASE_URL`) |
| `pytest --cov=src --cov-report=term-missing` | Coverage report (advisory)                       |

Test layout: `tests/unit/`, `tests/integration/` — see strategy doc for target structure.

## Commands

| Command                    | Description                                              |
| -------------------------- | -------------------------------------------------------- |
| `make install-dev`         | Install package in editable mode with dev tools          |
| `make lint`                | Run Ruff linter                                          |
| `make format`              | Auto-format with Ruff                                    |
| `make typecheck`           | Run MyPy strict mode                                     |
| `make test`                | Run pytest (173 tests)                                   |
| `make migrate`             | Apply Alembic migrations (Project Brain)                 |
| `make migrate-new MSG=...` | Create a new Alembic revision                            |
| `make import-lint`         | Verify architectural import boundaries                   |
| `make ci`                  | Run lint + typecheck + test + import-lint                |
| `make docs-check`          | Documentation Gate — metadata, links, ADR refs (Phase 1) |
| `make tree`                | Show `src/` folder structure                             |

## Project Structure

See [Software Architecture Bible](docs/Software_Architecture_Bible.md) Chapter 20, [Monorepo Architecture](docs/development/MONOREPO_ARCHITECTURE.md) (target layout), [C4 Level 4](docs/c4/04-code-organization.md), and [API Architecture](docs/architecture/API_ARCHITECTURE.md).

```
src/
├── shared/          # Shared kernel, DI container, domain errors/types
├── platform/        # Studio Brain, Workflow, Human Actors, KR, Genome (scaffold)
├── atlas/
│   └── project_brain/   # IMPLEMENTED — domain, application, infrastructure, api
├── design_critic/   # scaffold
├── orion/           # scaffold
├── nexus/           # scaffold
├── lumen/           # scaffold
└── ai_gateway/      # scaffold
```

### Project Brain (Sprint 1.4 — implemented)

```
src/atlas/project_brain/
├── domain/          # Aggregate, entities, value objects, events, domain services, ports
├── application/     # Commands, queries, DTOs, 8 use cases
├── infrastructure/  # InMemory, SQLite, PostgreSQL repositories; mapper; Alembic
└── api/             # FastAPI app, routers, models, mappers, composition root
```

All other bounded contexts retain layer package scaffolds only (`__init__.py`).

## Running the API

```python
from atlas.project_brain.api import create_app

app = create_app()
# uvicorn atlas.project_brain.api.app:create_app --factory
```

Endpoints:

| Method | Path                                  | Description          |
| ------ | ------------------------------------- | -------------------- |
| `GET`  | `/health`                             | Liveness check       |
| `POST` | `/api/v1/project-brains`              | Create Project Brain |
| `GET`  | `/api/v1/project-brains/{project_id}` | Get Project Brain    |
| `GET`  | `/docs`                               | Swagger UI           |
| `GET`  | `/openapi.json`                       | OpenAPI schema       |

## Tooling

| Tool          | Config                    | Purpose                             |
| ------------- | ------------------------- | ----------------------------------- |
| Ruff          | `pyproject.toml`          | Lint + format                       |
| MyPy          | `pyproject.toml`          | Strict type checking                |
| Pytest        | `pyproject.toml`          | Tests                               |
| import-linter | `pyproject.toml`          | Enforce layer boundaries (ADR-0001) |
| pre-commit    | `.pre-commit-config.yaml` | Git hooks                           |
| EditorConfig  | `.editorconfig`           | Editor consistency                  |

## Repository Adapter Configuration

Select the persistence backend via environment variables (interim config per ADR-0022):

| Variable                | Values                         | Default                             |
| ----------------------- | ------------------------------ | ----------------------------------- |
| `PE_REPOSITORY_ADAPTER` | `memory`, `sqlite`, `postgres` | `memory`                            |
| `SQLITE_DATABASE_PATH`  | File path                      | `./data/project_brain.db`           |
| `DATABASE_URL`          | SQLAlchemy URL                 | Required when adapter is `postgres` |

Examples:

```bash
# In-memory (default)
PE_REPOSITORY_ADAPTER=memory make test

# SQLite file persistence
PE_REPOSITORY_ADAPTER=sqlite SQLITE_DATABASE_PATH=./data/project_brain.db uvicorn atlas.project_brain.api.app:create_app --factory

# PostgreSQL
export DATABASE_URL=postgresql+psycopg://pe:pe@localhost:5432/pe_ai_studio
export PE_REPOSITORY_ADAPTER=postgres
uvicorn atlas.project_brain.api.app:create_app --factory
```

### Migrations

Apply schema migrations before or at adapter startup (SQLite/Postgres adapters run Alembic on init):

```bash
make migrate
```

Create a new revision:

```bash
make migrate-new MSG="add example table"
```

### Local PostgreSQL (Docker)

```bash
docker run --name pe-postgres -e POSTGRES_USER=pe -e POSTGRES_PASSWORD=pe \
  -e POSTGRES_DB=pe_ai_studio -p 5432:5432 -d postgres:16

export DATABASE_URL=postgresql+psycopg://pe:pe@localhost:5432/pe_ai_studio
pytest -m postgres
```

Postgres contract tests are marked `@pytest.mark.postgres` and skip when `DATABASE_URL` is unset.

## Dependency Injection

Project Brain wires dependencies via the composition root in `api/dependencies.py`:

```python
from atlas.project_brain.api import create_app, create_container

container = create_container()  # reads PE_REPOSITORY_ADAPTER
app = create_app()
```

Shared container primitive:

```python
from shared.di import Container

container = Container()
container.register(MyPort, MyImplementation())
service = container.resolve(MyPort)
```

## Important: `platform` Package Name

Python ships a stdlib module named `platform` that conflicts with `src/platform/`.
Tests and import-linter use a bootstrap that prepends `src/` to `sys.path` before
stdlib resolution. When running tools manually, use:

```bash
PYTHONPATH=src pytest
python scripts/run_import_linter.py
```

Import-linter enforces bounded-context contracts (e.g., atlas must not import design_critic directly; bounded contexts must not import ai_gateway).

## Documentation Gate (Phase 1)

Validate architecture documentation before doc PRs and at sprint close:

```bash
make docs-check
```

Checks: metadata on Tier-1 docs, Implementation Version sync, ADR references, broken links, stale implementation markers (warnings).

**Phase 1:** Local + sprint-close gate. GitHub Actions runs docs-check as an **optional warning** (non-blocking). See [Documentation Governance](docs/DOCUMENTATION_GOVERNANCE.md).

## Constitution

Before writing business logic, read [docs/00_Constitution.md](docs/00_Constitution.md).

## Architecture Documentation

| Document                                                                        | Purpose                         |
| ------------------------------------------------------------------------------- | ------------------------------- |
| [Architecture Index](docs/architecture/README.md)                               | Layer documentation hub         |
| [Domain Architecture](docs/architecture/DOMAIN_ARCHITECTURE.md)                 | Domain Layer reference          |
| [Application Architecture](docs/architecture/APPLICATION_ARCHITECTURE.md)       | Application Layer reference     |
| [Infrastructure Architecture](docs/architecture/INFRASTRUCTURE_ARCHITECTURE.md) | Infrastructure Layer reference  |
| [API Architecture](docs/architecture/API_ARCHITECTURE.md)                       | Presentation Layer reference    |
| [ADR-0025](adr/0025-presentation-layer.md)                                      | Presentation Layer decisions    |
| [Governance](docs/GOVERNANCE.md)                                                | Process and hierarchy           |
| [Documentation Governance](docs/DOCUMENTATION_GOVERNANCE.md)                    | Freshness and `make docs-check` |
| [Sprint 2 Validation](docs/SPRINT_2_VALIDATION.md)                              | Current implementation status   |
| [Sprint 1.4 Validation](docs/SPRINT_1.4_VALIDATION.md)                          | Previous sprint baseline        |
| [C4 Model](docs/c4/README.md)                                                   | Structural views                |

## Next Sprint

Sprint 3 targets domain event bus / messaging per [Roadmap 2.0 Phase 3](docs/ROADMAP_2_0.md). Domain and application use case signatures remain unchanged; a `DomainEventPublisher` port adapter is added in infrastructure.
