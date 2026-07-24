# Catálogo Oficial de Aggregate Roots — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                                |
| ----------------------------- | ---------------------------------------------------- |
| **Versão**                    | 1.0                                                  |
| **Status**                    | Ativo                                                |
| **Tipo**                      | Referência enterprise — aggregate roots (DDD tático) |
| **Arquitetura de referência** | v1.0 (congelada)                                     |
| **Owner**                     | Domain Architecture                                  |
| **Última revisão**            | 2026-07-23                                           |
| **Audiência**                 | Arquitetos, engenharia sénior, agentes de IA         |

**Referências:** [Domain Model](DOMAIN_MODEL.md) · [Domain Events Catalog](DOMAIN_EVENTS_CATALOG.md) · [ADR-0003](../adr/0003-project-brain-central-aggregate.md) · [Software Architecture Bible Ch. 5](Software_Architecture_Bible.md) · Código: `src/shared/domain/aggregate_root.py`

**Legenda de estado:** ✅ Implementado · 🟡 Parcial · ⬜ Planificado (scaffold)

**Índice de aggregate roots**

| ID    | Aggregate Root               | Bounded Context      | Estado | Complexidade |
| ----- | ---------------------------- | -------------------- | ------ | ------------ |
| AR-01 | `ProjectBrain`               | Project Brain        | ✅     | **Alta**     |
| AR-02 | `StudioBrain`                | Studio Brain         | ⬜     | Alta         |
| AR-03 | `KnowledgeScope`             | Knowledge Model      | ⬜     | Média        |
| AR-04 | `IntentCollection`           | Intent Engine        | ⬜     | Média        |
| AR-05 | `DesignLanguageApplication`  | Design Language      | ⬜     | Baixa        |
| AR-06 | `Critique`                   | Design Critic        | ⬜     | Média        |
| AR-07 | `GenomePrincipleSet`         | Genome (×7)          | ⬜     | Média        |
| AR-08 | `KnowledgeRepositoryCatalog` | Knowledge Repository | ⬜     | Alta         |
| AR-09 | `OptimizationRun`            | ORION                | ⬜     | Média        |
| AR-10 | `PresentationPackage`        | LUMEN                | ⬜     | Média        |

**Nota arquitectural:** NEXUS não possui aggregate root canónico — executa via ports e regista `GeometryReference` no Project Brain (ADR-0018). Human Actors usa entidade `HumanActor`, não AR.

---

## AR-01 — `ProjectBrain`

| Campo               | Valor                                                      |
| ------------------- | ---------------------------------------------------------- |
| **Bounded Context** | `atlas/project_brain`                                      |
| **Pacote**          | `src/atlas/project_brain/domain/entities/project_brain.py` |
| **ID**              | `ProjectId`                                                |
| **Base**            | `AggregateRoot[ProjectId]`                                 |
| **Estado**          | ✅ **Implementado** (Sprint 1.4–2)                         |
| **Complexidade**    | **Alta** — 6 entidades, 15+ VOs, workflow gates, 9 eventos |

### Responsabilidade

Única **fonte de verdade** por projecto arquitectónico: identidade, cliente, documentos, decisões, restrições, tarefas, reuniões, referências geométricas, workflow e brand — sem geometria canónica nem conhecimento estruturado inline (apenas refs futuras).

### Invariantes

| ID        | Invariante                                                                                  |
| --------- | ------------------------------------------------------------------------------------------- |
| INV-PB-01 | Um `ProjectBrain` por `ProjectId`                                                           |
| INV-PB-02 | Mutações apenas com `status == ACTIVE` (`ensure_active()`)                                  |
| INV-PB-03 | IDs únicos dentro de cada coleção (document, decision, constraint, task, meeting, geometry) |
| INV-PB-04 | `Decision` imutável após criação (ADR-0017)                                                 |
| INV-PB-05 | Autoria humana em decisões (`AuthorshipGuard`)                                              |
| INV-PB-06 | Workflow avança **uma** etapa por vez                                                       |
| INV-PB-07 | Geometria só após stage ≥ `GEOMETRY` (Constitution)                                         |
| INV-PB-08 | Gates de workflow validados antes de `WorkflowAdvanced`                                     |
| INV-PB-09 | `Task` deve linkar a `Decision` ou `Constraint`                                             |
| INV-PB-10 | Sem entidades de outros BCs embutidas                                                       |

### Factories

| Factory                 | Assinatura                                                 | Emite                 |
| ----------------------- | ---------------------------------------------------------- | --------------------- |
| `ProjectBrain.create()` | `project_name`, `client`, `created_by`, opcionais identity | `ProjectBrainCreated` |

### Métodos públicos

| Método                               | Descrição                   | Evento                                                 |
| ------------------------------------ | --------------------------- | ------------------------------------------------------ |
| `create()`                           | Factory — novo projecto     | `ProjectBrainCreated`                                  |
| `register_document()`                | Regista metadados documento | `DocumentRegistered`                                   |
| `update_document_ingestion_status()` | Transição status ingestão   | —                                                      |
| `record_decision()`                  | Append decisão imutável     | `DecisionRecorded`                                     |
| `add_constraint()`                   | Append restrição            | `ConstraintAdded`                                      |
| `create_task()`                      | Nova tarefa                 | `TaskCreated`                                          |
| `update_task_status()`               | Transição task              | —                                                      |
| `record_meeting()`                   | Append reunião              | `MeetingRecorded`                                      |
| `register_geometry_reference()`      | Regista ref geométrica      | `GeometryReferenceRegistered` ou `ProjectStageBlocked` |
| `set_brand_profile()`                | Define brand                | —                                                      |
| `update_brand_profile()`             | Actualiza brand existente   | —                                                      |
| `advance_workflow_stage()`           | Avança pipeline             | `WorkflowAdvanced` ou `ProjectStageBlocked`            |
| `to_canonical_view()`                | Snapshot read-only          | —                                                      |
| `ensure_active()`                    | Guard lifecycle             | —                                                      |

### Eventos emitidos

`ProjectBrainCreated` · `DocumentRegistered` · `DecisionRecorded` · `ConstraintAdded` · `TaskCreated` · `MeetingRecorded` · `GeometryReferenceRegistered` · `WorkflowAdvanced` · `ProjectStageBlocked`

### Entidades internas

| Entidade     | ID             | Mutabilidade    |
| ------------ | -------------- | --------------- |
| `Document`   | `DocumentId`   | Status ingestão |
| `Decision`   | `DecisionId`   | **Imutável**    |
| `Constraint` | `ConstraintId` | Append-only     |
| `Task`       | `TaskId`       | Status          |
| `Meeting`    | `MeetingId`    | Append-only     |

### Value Objects

| VO / Enum                 | Uso                                                                                                            |
| ------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `ProjectIdentity`         | Nome, descrição, budget, schedule, event_context                                                               |
| `ClientReference`         | Cliente                                                                                                        |
| `BrandProfile`            | Guidelines marca                                                                                               |
| `WorkflowState`           | Stage + histórico                                                                                              |
| `WorkflowStage`           | 8 estágios pipeline                                                                                            |
| `WorkflowStageTransition` | Transição individual                                                                                           |
| `GeometryReference`       | Metadados engine (sem mesh)                                                                                    |
| `AuthorshipAttribution`   | Autor + assisted_by_ai                                                                                         |
| `SourceReference`         | Origem constraint/decision                                                                                     |
| `ProjectBrainSnapshot`    | Vista canónica                                                                                                 |
| `ProjectLifecycleStatus`  | ACTIVE, ARCHIVED                                                                                               |
| Enums                     | `DocumentType`, `IngestionStatus`, `ConstraintCategory`, `ConstraintSeverity`, `TaskStatus`, `ExecutionEngine` |

### Regras de negócio

| Regra                     | Mecanismo                                |
| ------------------------- | ---------------------------------------- |
| Knowledge before geometry | Gate geometry + workflow order           |
| Human authorship          | `AuthorshipGuard.ensure_human_author()`  |
| Workflow gates            | `_workflow_prerequisite_violation()`     |
| Document ingestion FSM    | `Document.transition_ingestion_status()` |
| Task status FSM           | `Task.transition_status()`               |

### Estados — Lifecycle projecto

```mermaid
stateDiagram-v2
    [*] --> ACTIVE: create()
    ACTIVE --> ARCHIVED: archive() [futuro]
    ARCHIVED --> [*]
```

| Estado     | Descrição                               |
| ---------- | --------------------------------------- |
| `ACTIVE`   | Mutações permitidas                     |
| `ARCHIVED` | Read-only (⬜ `ProjectArchived` futuro) |

### Estados — Workflow (facet)

```mermaid
stateDiagram-v2
    direction LR
    KNOWLEDGE --> UNDERSTANDING
    UNDERSTANDING --> PLANNING
    PLANNING --> ARCHITECTURE
    ARCHITECTURE --> PARAMETRIC_STRATEGY
    PARAMETRIC_STRATEGY --> GEOMETRY
    GEOMETRY --> DOCUMENTATION
    DOCUMENTATION --> PRESENTATION
    PRESENTATION --> [*]
```

### Transições — Workflow gates

| Para stage            | Pré-requisito                         |
| --------------------- | ------------------------------------- |
| `UNDERSTANDING`       | ≥1 documento `IngestionStatus.PARSED` |
| `PLANNING`            | ≥1 constraint                         |
| `ARCHITECTURE`        | ≥1 decision humana                    |
| `PARAMETRIC_STRATEGY` | ≥1 decision (plano aprovado)          |
| `GEOMETRY`            | ≥1 decision (estratégia paramétrica)  |
| `DOCUMENTATION`       | ≥1 geometry reference                 |
| `PRESENTATION`        | ≥1 geometry reference                 |

### Transições — Document ingestion

```
PENDING → PARSING | FAILED | REQUIRES_REVIEW
PARSING → PARSED | FAILED | REQUIRES_REVIEW
PARSED → REQUIRES_REVIEW
FAILED → PENDING | REQUIRES_REVIEW
REQUIRES_REVIEW → PARSING | FAILED
```

### Transições — Task status

```
OPEN ↔ IN_PROGRESS ↔ BLOCKED
OPEN | IN_PROGRESS → DONE (terminal)
```

### Diagrama UML

```mermaid
classDiagram
    class ProjectBrain {
        +ProjectId id
        +ProjectIdentity identity
        +ClientReference client
        +ProjectLifecycleStatus status
        +WorkflowState workflow_state
        +BrandProfile brand_profile
        +create()
        +register_document()
        +record_decision()
        +add_constraint()
        +create_task()
        +record_meeting()
        +register_geometry_reference()
        +advance_workflow_stage()
    }

    class Document
    class Decision
    class Constraint
    class Task
    class Meeting
    class GeometryReference

    AggregateRoot <|-- ProjectBrain
    ProjectBrain "1" *-- "0..*" Document
    ProjectBrain "1" *-- "0..*" Decision
    ProjectBrain "1" *-- "0..*" Constraint
    ProjectBrain "1" *-- "0..*" Task
    ProjectBrain "1" *-- "0..*" Meeting
    ProjectBrain "1" *-- "0..*" GeometryReference
    ProjectBrain *-- WorkflowState
    ProjectBrain ..> AuthorshipGuard : uses
```

### Dependências

| Tipo           | Dependência                                             |
| -------------- | ------------------------------------------------------- |
| Shared kernel  | `AggregateRoot`, branded IDs, errors, `DomainEvent`     |
| Domain service | `AuthorshipGuard` (🟡 migrar Human Actors)              |
| Port           | `ProjectBrainRepository`                                |
| Cross-BC       | **Nenhum import** — refs VOs futuros + eventos          |
| Downstream     | KM, IE, DC, Workflow, ORION, NEXUS, LUMEN (via eventos) |

### Critérios de consistência

| Critério              | Enforcement                                               |
| --------------------- | --------------------------------------------------------- |
| Transacção UC         | Um `save()` por operação application                      |
| Eventos               | Emitidos antes de persistência; `pull_events()` após save |
| Unicidade IDs         | Validação in-memory no agregado                           |
| Immutability Decision | Dataclass frozen + sem mutators                           |
| Testes                | 142+ unit tests domínio PB                                |

---

## AR-02 — `StudioBrain`

| Campo               | Valor                                          |
| ------------------- | ---------------------------------------------- |
| **Bounded Context** | `platform/studio_brain`                        |
| **Estado**          | ⬜ Planificado                                 |
| **Complexidade**    | **Alta** — firm-scoped, múltiplas facetas refs |

### Responsabilidade

Fonte de verdade **office-level**: identidade escritório, índice projectos, políticas workflow, refs repositório e genome — nunca estado canónico de projecto.

### Invariantes

| ID        | Invariante                                       |
| --------- | ------------------------------------------------ |
| INV-SB-01 | Um `StudioBrain` por `StudioId`                  |
| INV-SB-02 | Genome learning escreve aqui, nunca no PB        |
| INV-SB-03 | Project links são refs (`ProjectId`), não cópias |
| INV-SB-04 | Princípios genome requerem aprovação humana      |

### Factories

| Factory                | Emite                |
| ---------------------- | -------------------- |
| `StudioBrain.create()` | `StudioBrainCreated` |

### Métodos públicos (planeados)

| Método                        | Evento                              |
| ----------------------------- | ----------------------------------- |
| `link_active_project()`       | `ProjectLinkedToStudio`             |
| `archive_completed_project()` | `ProjectCompletedInStudio`          |
| `update_workflow_policies()`  | —                                   |
| `index_genome_principle()`    | handler de `GenomePrincipleLearned` |

### Eventos emitidos / consumidos

| Emitidos                                      | Consumidos                                                          |
| --------------------------------------------- | ------------------------------------------------------------------- |
| `StudioBrainCreated`, `ProjectLinkedToStudio` | `ProjectBrainCreated`, `ProjectCompleted`, `GenomePrincipleLearned` |

### Entidades internas

`Supplier` (fornecedor firma) — planeado

### Value Objects

`OfficeIdentity`, `OfficeStandards`, `WorkflowPolicies`, `ProjectLinkRef`, refs KR/Genome

### Lifecycle

```mermaid
stateDiagram-v2
    [*] --> ACTIVE: create()
    ACTIVE --> ACTIVE: evolve()
```

Persistente — sem arquivo terminal.

### Dependências

Project Brain (refs) · Knowledge Repository (owns) · Genome ×7 · Workflow policies

### Critérios de consistência

Firm-scoped transacção; eventos para cross-project learning; ADR firm aggregate.

---

## AR-03 — `KnowledgeScope`

| Campo               | Valor                   |
| ------------------- | ----------------------- |
| **Bounded Context** | `atlas/knowledge_model` |
| **Estado**          | ⬜ Planificado          |
| **Complexidade**    | **Média**               |

### Responsabilidade

Conjunto consistente de conhecimento **por projecto** — items + relações; abstracção vendor-independent (PRD-002).

### Invariantes

| ID        | Invariante                                                      |
| --------- | --------------------------------------------------------------- |
| INV-KM-01 | Um scope por `ProjectId`                                        |
| INV-KM-02 | Todo `KnowledgeItem` tem `SourceReference`                      |
| INV-KM-03 | Confidence obrigatório 0.0–1.0 em extracções IA                 |
| INV-KM-04 | `RequiresReview` abaixo de threshold — não promover a canonical |

### Factories

`KnowledgeScope.create(project_id)` — trigger por `DocumentRegistered` handler

### Métodos públicos (planeados)

| Método                     | Evento                   |
| -------------------------- | ------------------------ |
| `add_item()`               | `KnowledgeItemAdded`     |
| `add_relation()`           | `KnowledgeRelationAdded` |
| `confirm_item()`           | interno                  |
| `mark_document_ingested()` | `DocumentIngested`       |

### Entidades / VOs

| Tipo   | Nome                                                  |
| ------ | ----------------------------------------------------- |
| Entity | `KnowledgeItem`                                       |
| VO     | `KnowledgeRelation`, `KnowledgeScope` (root envelope) |

### Lifecycle

```mermaid
stateDiagram-v2
    [*] --> EMPTY: create on first doc
    EMPTY --> POPULATING: add_item
    POPULATING --> POPULATING: add_item/relation
    POPULATING --> UNDER_REVIEW: low confidence items
    UNDER_REVIEW --> POPULATING: human confirm
```

### Dependências

Project Brain (trigger) · AI Gateway via `KnowledgeIndexer` port · Graph/vector infra

### Critérios de consistência

Scope + items numa transacção; relações só entre items do mesmo scope.

---

## AR-04 — `IntentCollection`

| Campo               | Valor                 |
| ------------------- | --------------------- |
| **Bounded Context** | `atlas/intent_engine` |
| **Estado**          | ⬜ Planificado        |
| **Complexidade**    | **Média**             |

### Responsabilidade

Agregar **intents humanos** e **goals derivados** por projecto; decomposição via port `IntentDecomposer`.

### Invariantes

| ID        | Invariante                           |
| --------- | ------------------------------------ |
| INV-IE-01 | Só humanos declaram `Intent`         |
| INV-IE-02 | Goals IA requerem confirmação humana |
| INV-IE-03 | Goals referenciam `IntentId` origem  |

### Factories

`IntentCollection.for_project(project_id)`

### Métodos públicos (planeados)

| Método             | Evento                     |
| ------------------ | -------------------------- |
| `declare_intent()` | `IntentDeclared`           |
| `derive_goal()`    | `ArchitecturalGoalDerived` |
| `confirm_goal()`   | —                          |

### Entidades

`Intent`, `ArchitecturalGoal`

### Lifecycle goal

```mermaid
stateDiagram-v2
    [*] --> PROPOSED: derive_goal (AI)
    PROPOSED --> CONFIRMED: human confirm
    PROPOSED --> REJECTED: human reject
    CONFIRMED --> [*]
```

### Dependências

Human Actors · Design Language context · Project Brain ref · AI Gateway

---

## AR-05 — `DesignLanguageApplication`

| Campo               | Valor                   |
| ------------------- | ----------------------- |
| **Bounded Context** | `atlas/design_language` |
| **Estado**          | ⬜ Planificado          |
| **Complexidade**    | **Baixa**               |

### Responsabilidade

Aplicar perfil de linguagem de design a um projecto e produzir interpretações por dimensão.

### Invariantes

| ID        | Invariante                             |
| --------- | -------------------------------------- |
| INV-DL-01 | Separado de Genome (Bible §13.4)       |
| INV-DL-02 | Interpretações advisory — não decisões |

### Métodos / Eventos

| Método            | Evento                  |
| ----------------- | ----------------------- |
| `apply_profile()` | `DesignLanguageApplied` |

### Entidades / VOs

`DesignLanguageProfile`, `LanguageInterpretation`

### Dependências

Catálogo estático · Intent Engine (downstream) · AI Gateway (interpreter)

---

## AR-06 — `Critique`

| Campo               | Valor           |
| ------------------- | --------------- |
| **Bounded Context** | `design_critic` |
| **Estado**          | ⬜ Planificado  |
| **Complexidade**    | **Média**       |

### Responsabilidade

Registo de avaliação **advisory** de proposta — scores, findings, evidence; nunca muta PB.

### Invariantes

| ID        | Invariante                                         |
| --------- | -------------------------------------------------- |
| INV-DC-01 | Advisory only — não bloqueia pipeline directamente |
| INV-DC-02 | Trigger ou aprovação humana                        |
| INV-DC-03 | Target ref obrigatório                             |
| INV-DC-04 | Recommendations non-binding                        |

### Factories

`Critique.start(project_id, target_ref, evaluator)`

### Métodos (planeados)

| Método          | Evento              |
| --------------- | ------------------- |
| `add_finding()` | —                   |
| `publish()`     | `CritiquePublished` |

### Entidades

`EvaluationFinding` (dimensão, score 0–100, severity, evidence, recommendation)

### Lifecycle

```mermaid
stateDiagram-v2
    [*] --> DRAFT: start
    DRAFT --> EVALUATING: evaluate (AI assist)
    EVALUATING --> DRAFT: add findings
    DRAFT --> PUBLISHED: publish()
    PUBLISHED --> [*]
```

### Dependências

Read ACL: Project Brain, KR, NEXUS metadata · `CritiqueEvaluator` → AI Gateway

---

## AR-07 — `GenomePrincipleSet`

| Campo               | Valor                                         |
| ------------------- | --------------------------------------------- |
| **Bounded Context** | `platform/genome/{domain}/` (×7)              |
| **Estado**          | ⬜ Planificado                                |
| **Complexidade**    | **Média** (×7 instâncias deploy independente) |

### Responsabilidade

Conjunto de princípios aprendidos por **domínio genome** (spatial, material, lighting, composition, experience, construction, brand) — DNA textual do escritório.

### Invariantes

| ID        | Invariante                                     |
| --------- | ---------------------------------------------- |
| INV-GM-01 | Sem geometria, drawings ou projectos completos |
| INV-GM-02 | Aprovação humana antes de canónico             |
| INV-GM-03 | Nunca copiar forma — só princípios             |
| INV-GM-04 | Separado de Design Language                    |

### Domínios (7 ARs isomórficos)

| Domínio      | Aprende               |
| ------------ | --------------------- |
| Spatial      | Proporção, hierarquia |
| Material     | Materialidade         |
| Lighting     | Filosofia luz         |
| Composition  | Ritmo, eixo           |
| Experience   | Jornada visitante     |
| Construction | Detalhe construtivo   |
| Brand        | Marca no espaço       |

### Métodos / Eventos

| Método                | Evento                   |
| --------------------- | ------------------------ |
| `propose_principle()` | interno                  |
| `approve_principle()` | `GenomePrincipleLearned` |
| `retire_principle()`  | futuro                   |

### Entidade

`GenomePrinciple` — statement, rationale, learned_from_project_ref?, confidence

### Lifecycle princípio

```mermaid
stateDiagram-v2
    [*] --> CANDIDATE: extract post-project
    CANDIDATE --> APPROVED: human approve
    CANDIDATE --> REJECTED: human reject
    APPROVED --> RETIRED: retire [futuro]
```

### Dependências

Studio Brain (owner index) · `ProjectCompleted` · Human Actors approval

---

## AR-08 — `KnowledgeRepositoryCatalog`

| Campo               | Valor                                  |
| ------------------- | -------------------------------------- |
| **Bounded Context** | `platform/knowledge_repository`        |
| **Estado**          | ⬜ Planificado                         |
| **Complexidade**    | **Alta** — multi-categoria, versioning |

### Responsabilidade

Memória de longo prazo do escritório — clients, brands, materials, lessons, failures, best practices (PRD-003); Office Memory como capability interna.

### Invariantes

| ID        | Invariante                                               |
| --------- | -------------------------------------------------------- |
| INV-KR-01 | Firm-scoped                                              |
| INV-KR-02 | Failures first-class                                     |
| INV-KR-03 | Append-only versioning em entries                        |
| INV-KR-04 | PB referencia via `RepositoryReference` — sem duplicação |

### Entidades

`RepositoryEntry` (base), `LessonLearned`, `FailureRecord`, `BestPractice`

### Métodos / Eventos (planeados)

| Método             | Evento                               |
| ------------------ | ------------------------------------ |
| `record_lesson()`  | `LessonLearnedRecorded`              |
| `record_failure()` | interno                              |
| `version_entry()`  | `RepositoryEntryVersioned` (interno) |

### Dependências

Studio Brain (ownership) · Project Completed handlers · Design Critic read

---

## AR-09 — `OptimizationRun`

| Campo               | Valor          |
| ------------------- | -------------- |
| **Bounded Context** | `orion`        |
| **Estado**          | ⬜ Planificado |
| **Complexidade**    | **Média**      |

### Responsabilidade

Unidade transaccional de execução paramétrica/optimização — liga definição GH a outputs para NEXUS.

### Invariantes

| ID        | Invariante                             |
| --------- | -------------------------------------- |
| INV-OR-01 | Workflow stage ≥ `PARAMETRIC_STRATEGY` |
| INV-OR-02 | Output são refs, não geometria domain  |
| INV-OR-03 | Sem knowledge canónico inline          |

### Entidades

`ParametricDefinition` (child/config), `OptimizationRun` (root)

### Lifecycle run

```mermaid
stateDiagram-v2
    [*] --> QUEUED
    QUEUED --> RUNNING
    RUNNING --> COMPLETED: success
    RUNNING --> FAILED: error
    COMPLETED --> [*]
```

### Eventos

`ParametricExecutionCompleted` → NEXUS

### Dependências

Workflow gate · `ParametricExecutionPort` · Grasshopper adapter

---

## AR-10 — `PresentationPackage`

| Campo               | Valor          |
| ------------------- | -------------- |
| **Bounded Context** | `lumen`        |
| **Estado**          | ⬜ Planificado |
| **Complexidade**    | **Média**      |

### Responsabilidade

Agregar jobs de render e artefactos finais de apresentação por entrega stakeholder.

### Invariantes

| ID        | Invariante                            |
| --------- | ------------------------------------- |
| INV-LM-01 | Subordinado a geometry refs           |
| INV-LM-02 | Workflow ≥ `PRESENTATION`             |
| INV-LM-03 | Ficheiros em storage — domain só refs |

### Entidades

`RenderJob` (child), `PresentationPackage` (root)

### Lifecycle package

```mermaid
stateDiagram-v2
    [*] --> COMPOSING: create
    COMPOSING --> RENDERING: queue jobs
    RENDERING --> COMPLETE: all jobs done
    COMPLETE --> DELIVERED: publish
```

### Eventos

`VisualizationCompleted`, `PresentationGenerated`

### Dependências

NEXUS geometry refs · Object storage · Project Brain ref update

---

## Mapa de aggregate roots na plataforma

```mermaid
flowchart TB
    subgraph atlas [ATLAS]
        PB[ProjectBrain ✅]
        KS[KnowledgeScope]
        IC[IntentCollection]
        DLA[DesignLanguageApplication]
    end

    subgraph platform [Platform]
        SB[StudioBrain]
        KRC[KnowledgeRepositoryCatalog]
        GPS[GenomePrincipleSet ×7]
    end

    subgraph engines [Engines]
        CR[Critique]
        OR[OptimizationRun]
        PP[PresentationPackage]
    end

    SB --> KRC
    SB --> GPS
    PB -.->|refs| KS & IC & DLA
    PB -.->|refs| SB
    CR -.->|reads| PB
    OR -->|refs| PB
    PP -.->|refs| PB

    classDef impl fill:#1a365d,color:#fff
    class PB impl
```

---

## Matriz comparativa

| AR                         | Entidades filhas | Eventos | Workflow coupling | Persistência |
| -------------------------- | ---------------- | ------- | ----------------- | ------------ |
| ProjectBrain               | 5 + geo VOs      | 9       | **Alto**          | ✅ PG/SQLite |
| StudioBrain                | 1+               | 3+      | Médio             | ⬜           |
| KnowledgeScope             | N items          | 3       | Médio             | ⬜           |
| IntentCollection           | intents+goals    | 2       | Médio             | ⬜           |
| DesignLanguageApplication  | profile          | 1       | Baixo             | ⬜           |
| Critique                   | findings         | 1       | Baixo             | ⬜           |
| GenomePrincipleSet         | principles       | 1       | Pós-projecto      | ⬜           |
| KnowledgeRepositoryCatalog | multi-type       | 2+      | Pós-projecto      | ⬜           |
| OptimizationRun            | definition       | 1       | Gate parametric   | ⬜           |
| PresentationPackage        | render jobs      | 2       | Gate presentation | ⬜           |

---

## Padrões transversais

| Padrão               | Aplicação                                                |
| -------------------- | -------------------------------------------------------- |
| Base class           | `AggregateRoot[TId]` — `record_event()`, `pull_events()` |
| Factory              | `@classmethod create()` no AR                            |
| Mutations            | Só via métodos do AR                                     |
| IDs                  | Branded IDs em `shared/domain/types/`                    |
| Immutability         | Decisions, Meetings, Constraints append-only             |
| Cross-BC             | Eventos + ref VOs — zero entidades estrangeiras          |
| Consistency boundary | 1 transacção = 1 AR                                      |

---

## Governança

| Acção               | Requisito                               |
| ------------------- | --------------------------------------- |
| Novo AR             | ADR + entrada neste catálogo + PRD      |
| Nova entidade no PB | ADR-0003 amendment se facet obrigatória |
| Split AR            | ADR + migration event store             |
| Remover AR          | Proibido v1.x — deprecar facet          |

---

## Referências de implementação

| AR             | Código                                                     |
| -------------- | ---------------------------------------------------------- |
| `ProjectBrain` | `src/atlas/project_brain/domain/entities/project_brain.py` |
| Entidades PB   | `src/atlas/project_brain/domain/entities/`                 |
| Base           | `src/shared/domain/aggregate_root.py`                      |
| Testes         | `tests/unit/atlas/project_brain/`                          |

---

## Histórico do Documento

| Versão | Data       | Alterações                                      |
| ------ | ---------- | ----------------------------------------------- |
| 1.0    | 2026-07-23 | Catálogo oficial — 10 ARs — Domain Architecture |
