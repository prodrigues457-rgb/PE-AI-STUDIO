# Modelo de Domínio — PE AI Studio

## Metadados do Documento

| Campo                           | Valor                                                         |
| ------------------------------- | ------------------------------------------------------------- |
| **Versão**                      | 1.0                                                           |
| **Status**                      | Ativo                                                         |
| **Tipo**                        | Modelo de domínio enterprise (DDD estratégico + tático)       |
| **Arquitetura de referência**   | v1.0 (congelada)                                              |
| **Implementação de referência** | Sprint 2 — Project Brain completo                             |
| **Owner**                       | Software Architecture / Domain                                |
| **Última revisão**              | 2026-07-23                                                    |
| **Audiência**                   | Arquitetos, engenheiros sénior, product owners, agentes de IA |

**Referências:** [Software Architecture Bible](Software_Architecture_Bible.md) · [Domain Architecture](architecture/DOMAIN_ARCHITECTURE.md) · [C4 Level 4](c4/04-code-organization.md) · [Product Vision](PRODUCT_VISION.md) · [Constitution](00_Constitution.md)

---

## 1. Propósito deste documento

Este documento consolida **toda a modelagem de domínio** da plataforma PE AI Studio:

- Mapa de contextos (strategic DDD)
- Agregados, entidades, value objects, eventos, ports e serviços de domínio
- Estado **implementado** vs **planeado**
- Regras de integração inter-contextos
- Catálogo de identificadores e eventos
- Fases de implementação

**Regra de ouro:** a verdade de negócio vive no domínio; persistência, HTTP, IA e engines são adapters externos.

---

## 2. Princípios de modelagem

| Princípio                       | Origem          | Implicação                                              |
| ------------------------------- | --------------- | ------------------------------------------------------- |
| Conhecimento antes da geometria | Constitution §1 | Nenhum facet geométrico canónico sem contexto registado |
| Autoria humana preservada       | ADR-0015        | `AuthorshipGuard`; IA nunca autor de decisões           |
| Decisões imutáveis              | ADR-0017        | `Decision` append-only                                  |
| Referências, não geometria      | ADR-0018        | `GeometryReference` — metadados opacos                  |
| Dois agregados Brain            | Bible Ch. 5     | `ProjectBrain` (projeto) + `StudioBrain` (escritório)   |
| Comunicação por eventos         | ADR-0013        | Sem imports cross-BC no domínio                         |
| Ports no domínio                | ADR-0027        | `domain/ports/` por bounded context                     |
| Sem `shared/contracts/`         | ADR-0026        | Cada BC define os seus ports                            |

---

## 3. Mapa de contextos (Context Map)

```mermaid
flowchart TB
    subgraph core [Núcleo canónico]
        PB[Project Brain<br/>ATLAS]
        SB[Studio Brain<br/>Platform]
    end

    subgraph atlas [ATLAS — Raciocínio e Conhecimento]
        KM[Knowledge Model]
        IE[Intent Engine]
        DL[Design Language]
        RP[Reasoning & Planning]
    end

    subgraph platform [Platform Services]
        HA[Human Actors]
        WF[Workflow]
        KR[Knowledge Repository]
        GM[Genome ×7]
    end

    subgraph engines [Motores de avaliação e execução]
        DC[Design Critic]
        OR[ORION]
        NX[NEXUS]
        LM[LUMEN]
    end

    subgraph boundary [Fronteira técnica]
        GW[AI Gateway]
    end

    PB -->|refs + events| KM
    PB -->|refs + events| IE
    PB -->|refs + events| DL
    PB -->|refs + events| KR
    PB -->|refs + events| GM
    PB -->|refs + events| HA
    PB -->|refs| SB
    PB -->|refs + events| NX

    SB -->|owns| KR
    SB -->|owns| GM
    SB -->|refs| PB

    DC -.->|evaluates| PB
    OR -->|parametric| NX
    NX -->|geometry refs| PB
    LM -->|visualization| NX

    KM & IE & DL & DC -.->|via app layer| GW
```

### Relações entre contextos

| De            | Para          | Padrão                                 | Proibido                         |
| ------------- | ------------- | -------------------------------------- | -------------------------------- |
| Project Brain | Outros BCs    | Referências imutáveis + eventos        | Import de entidades estrangeiras |
| Studio Brain  | Project Brain | Referências a projetos activos/arquivo | Cópia de estado de projeto       |
| Engines       | Project Brain | Eventos + ports                        | Domínio importar SDKs            |
| Qualquer BC   | AI Gateway    | Apenas application/infrastructure      | Domínio importar LLM             |

---

## 4. Shared Kernel (`src/shared/domain/`)

### 4.1 Building blocks

| Tipo           | Classe base          | Ficheiro            |
| -------------- | -------------------- | ------------------- |
| Aggregate Root | `AggregateRoot[TId]` | `aggregate_root.py` |
| Entity         | `Entity[TId]`        | `entity.py`         |
| Value Object   | `ValueObject`        | `value_object.py`   |
| Domain Event   | `DomainEvent`        | `events/base.py`    |
| Domain Error   | hierarquia           | `errors/base.py`    |

### 4.2 Branded IDs (implementados)

| ID             | Tipo        | Uso                     |
| -------------- | ----------- | ----------------------- |
| `ProjectId`    | `BrandedId` | Project Brain           |
| `DocumentId`   | `BrandedId` | Documentos              |
| `DecisionId`   | `BrandedId` | Decisões                |
| `ConstraintId` | `BrandedId` | Restrições              |
| `TaskId`       | `BrandedId` | Tarefas                 |
| `MeetingId`    | `BrandedId` | Reuniões                |
| `GeometryId`   | `BrandedId` | Referências geométricas |
| `ActorId`      | `BrandedId` | Actores humanos         |

### 4.3 Branded IDs (planeados)

| ID                    | Contexto             |
| --------------------- | -------------------- |
| `StudioId`            | Studio Brain         |
| `KnowledgeItemId`     | Knowledge Model      |
| `IntentId`            | Intent Engine        |
| `ArchitecturalGoalId` | Intent Engine        |
| `CritiqueId`          | Design Critic        |
| `GenomePrincipleId`   | Genome               |
| `RepositoryEntryId`   | Knowledge Repository |
| `RenderJobId`         | LUMEN                |
| `OptimizationRunId`   | ORION                |

---

## 5. Bounded Context: Project Brain

**Pacote:** `src/atlas/project_brain/domain/`  
**Status:** **Implementado** (Sprint 1.4–2)  
**Agregado raiz:** `ProjectBrain` (ADR-0003)

### 5.1 Facetas obrigatórias (Bible Ch. 8.2)

| Faceta                    | Modelo                           | Status      |
| ------------------------- | -------------------------------- | ----------- |
| Client                    | `ClientReference` VO             | ✅          |
| Project                   | `ProjectIdentity` VO             | ✅          |
| Knowledge                 | `KnowledgeScopeRef` VO           | ⬜ Planeado |
| Intent                    | `IntentCollectionRef` VO         | ⬜ Planeado |
| Constraints               | `Constraint` entity              | ✅          |
| Decisions                 | `Decision` entity                | ✅          |
| Tasks                     | `Task` entity                    | ✅          |
| Meetings                  | `Meeting` entity                 | ✅          |
| Documents                 | `Document` entity                | ✅          |
| Geometry References       | `GeometryReference` VO (coleção) | ✅          |
| Brand Information         | `BrandProfile` VO                | ✅          |
| Workflow State            | `WorkflowState` VO               | ✅          |
| Knowledge Repository Refs | `RepositoryReference` VO         | ⬜ Planeado |
| Genome References         | `GenomeReference` VO             | ⬜ Planeado |
| Human Actors              | `ProjectActorRef` / roster       | ⬜ Planeado |
| Design Language           | `DesignLanguageRef` VO           | ⬜ Planeado |

### 5.2 Agregado `ProjectBrain`

**Ficheiro:** `entities/project_brain.py`

| Aspecto     | Detalhe                                                                 |
| ----------- | ----------------------------------------------------------------------- |
| ID          | `ProjectId`                                                             |
| Base        | `AggregateRoot[ProjectId]`                                              |
| Factory     | `ProjectBrain.create(...)` → emite `ProjectBrainCreated`                |
| Coleções    | documents, decisions, constraints, tasks, meetings, geometry_references |
| Estado      | workflow_state, brand_profile, lifecycle_status                         |
| Invariantes | Decisões imutáveis; workflow gates; `ensure_active()`                   |

**Comportamentos principais:**

| Método                                           | Evento                                      |
| ------------------------------------------------ | ------------------------------------------- |
| `create()`                                       | `ProjectBrainCreated`                       |
| `register_document()`                            | `DocumentRegistered`                        |
| `update_document_ingestion_status()`             | —                                           |
| `record_decision()`                              | `DecisionRecorded`                          |
| `add_constraint()`                               | `ConstraintAdded`                           |
| `create_task()` / `update_task_status()`         | `TaskCreated`                               |
| `record_meeting()`                               | `MeetingRecorded`                           |
| `register_geometry_reference()`                  | `GeometryReferenceRegistered`               |
| `advance_workflow_stage()`                       | `WorkflowAdvanced` ou `ProjectStageBlocked` |
| `set_brand_profile()` / `update_brand_profile()` | —                                           |

### 5.3 Entidades

| Entidade     | ID             | Mutabilidade                 | Ficheiro                 |
| ------------ | -------------- | ---------------------------- | ------------------------ |
| `Document`   | `DocumentId`   | Transições `IngestionStatus` | `entities/document.py`   |
| `Decision`   | `DecisionId`   | **Imutável**                 | `entities/decision.py`   |
| `Constraint` | `ConstraintId` | Append-only                  | `entities/constraint.py` |
| `Task`       | `TaskId`       | Transições `TaskStatus`      | `entities/task.py`       |
| `Meeting`    | `MeetingId`    | Append-only                  | `entities/meeting.py`    |

### 5.4 Value objects e enums (implementados)

| Value Object / Enum       | Descrição                                             |
| ------------------------- | ----------------------------------------------------- |
| `ProjectIdentity`         | name, description, budget, schedule, event_context    |
| `ClientReference`         | name, external_reference                              |
| `BrandProfile`            | guidelines, spatial rules (mutable via `update()`)    |
| `GeometryReference`       | engine, artifact_ref, version, created_at, created_by |
| `WorkflowState`           | current_stage + history                               |
| `WorkflowStageTransition` | from, to, occurred_at                                 |
| `AuthorshipAttribution`   | author_id, assisted_by_ai                             |
| `SourceReference`         | document_id ou label                                  |
| `ProjectBrainSnapshot`    | vista canónica read-only                              |
| `WorkflowStage`           | KNOWLEDGE → … → PRESENTATION (9 estágios)             |
| `TaskStatus`              | OPEN, IN_PROGRESS, BLOCKED, DONE                      |
| `IngestionStatus`         | PENDING, PARSING, PARSED, FAILED, REQUIRES_REVIEW     |
| `DocumentType`            | BRIEFING, MANUAL, BRANDBOOK, DWG, …                   |
| `ConstraintCategory`      | TECHNICAL, BUDGET, SCHEDULE, BRAND, …                 |
| `ConstraintSeverity`      | HARD, SOFT                                            |
| `ExecutionEngine`         | RHINO, REVIT, BLENDER, …                              |
| `ProjectLifecycleStatus`  | ACTIVE, ARCHIVED                                      |

### 5.5 Value objects planeados (facetas em falta)

```python
# Contratos conceptuais — implementação futura

@dataclass(frozen=True)
class KnowledgeScopeRef:
    scope_id: KnowledgeScopeId
    project_id: ProjectId
    linked_at: datetime

@dataclass(frozen=True)
class IntentCollectionRef:
    primary_intent_id: IntentId
    goal_ids: tuple[ArchitecturalGoalId, ...]

@dataclass(frozen=True)
class RepositoryReference:
    entry_id: RepositoryEntryId
    relevance_note: str
    linked_at: datetime

@dataclass(frozen=True)
class GenomeReference:
    principle_id: GenomePrincipleId
    domain: GenomeDomain  # spatial | material | ...
    applicability_note: str

@dataclass(frozen=True)
class ProjectActorRef:
    actor_id: ActorId
    role: ProjectRole  # lead | reviewer | client | ...

@dataclass(frozen=True)
class DesignLanguageRef:
    profile_id: DesignLanguageProfileId
    applied_at: datetime
    interpretation_ids: tuple[InterpretationId, ...]
```

### 5.6 Eventos de domínio

| Evento                        | Payload mínimo                   | Status           |
| ----------------------------- | -------------------------------- | ---------------- |
| `ProjectBrainCreated`         | project_id, identity             | ✅               |
| `DocumentRegistered`          | project_id, document_id, type    | ✅               |
| `DecisionRecorded`            | project_id, decision_id, author  | ✅               |
| `ConstraintAdded`             | project_id, constraint_id        | ✅               |
| `TaskCreated`                 | project_id, task_id              | ✅               |
| `MeetingRecorded`             | project_id, meeting_id           | ✅               |
| `WorkflowAdvanced`            | project_id, from_stage, to_stage | ✅               |
| `GeometryReferenceRegistered` | project_id, geometry_id          | ✅               |
| `ProjectStageBlocked`         | project_id, stage, reason        | ✅               |
| `DocumentIngested`            | project_id, document_id          | ⬜ Alias/fase IA |
| `ProjectCompleted`            | project_id, completed_at         | ⬜ Planeado      |
| `ProjectArchived`             | project_id                       | ⬜ Planeado      |

### 5.7 Serviços de domínio

| Serviço               | Responsabilidade                                           | Status                       |
| --------------------- | ---------------------------------------------------------- | ---------------------------- |
| `AuthorshipGuard`     | Rejeita `ai:*` como autor; retorna `AuthorshipAttribution` | ✅                           |
| `WorkflowGatekeeper`  | Valida pré-requisitos de pipeline                          | ⬜ Lógica inline no agregado |
| `ConstraintValidator` | Regras complexas de restrição                              | ⬜ Planeado                  |

### 5.8 Ports

| Port                     | Métodos                               | Status |
| ------------------------ | ------------------------------------- | ------ |
| `ProjectBrainRepository` | save, get_by_id, exists, list, delete | ✅     |

---

## 6. Bounded Context: Studio Brain

**Pacote:** `src/platform/studio_brain/domain/`  
**Status:** ⬜ **Scaffold** — modelagem definida, código pendente

### 6.1 Agregado `StudioBrain`

| Faceta                  | Tipo     | Descrição                               |
| ----------------------- | -------- | --------------------------------------- |
| Office Identity         | VO       | Nome, perfil, especializações, mercados |
| Knowledge Repository    | Ref      | Ponteiro para repositório firma         |
| Genome Domains          | Ref[]    | 7 domínios genome                       |
| Active Projects         | Ref[]    | `ProjectId` activos                     |
| Completed Projects      | Ref[]    | Arquivo para aprendizagem               |
| Human Actors            | Ref[]    | Roster firma                            |
| Office Standards        | VO       | Templates, convenções                   |
| Design Language Catalog | Ref[]    | Linguagens suportadas                   |
| Supplier Network        | Entity[] | Fornecedores firma                      |
| Workflow Policies       | VO       | Gates configuráveis por escritório      |

### 6.2 Regras de agregado

1. Único agregado firm-scoped.
2. Aprendizagem genome escreve aqui, nunca directamente no Project Brain.
3. Project Brain referencia Studio Brain — não o inverso para dados de projeto.

### 6.3 Ports planeados

| Port                    | Responsabilidade            |
| ----------------------- | --------------------------- |
| `StudioBrainRepository` | Persistência agregado firma |

### 6.4 Eventos planeados

| Evento                     | Significado                              |
| -------------------------- | ---------------------------------------- |
| `StudioBrainCreated`       | Escritório registado                     |
| `ProjectLinkedToStudio`    | Projeto activo associado                 |
| `ProjectCompletedInStudio` | Projeto arquivado — trigger aprendizagem |
| `GenomePrincipleLearned`   | Novo princípio office-level              |

---

## 7. Bounded Context: Knowledge Model

**Pacote:** `src/atlas/knowledge_model/domain/`  
**Status:** ⬜ **Scaffold**

### 7.1 Modelo tático

| Concepto            | Tipo         | Descrição                                                              |
| ------------------- | ------------ | ---------------------------------------------------------------------- |
| `KnowledgeItem`     | Entity       | Unidade de conhecimento: type, label, description, confidence, sources |
| `KnowledgeRelation` | Value Object | Relação tipada entre items                                             |
| `KnowledgeScope`    | Value Object | Conjunto de items+relations de um projeto                              |

### 7.2 Ports

| Port               | Responsabilidade                   |
| ------------------ | ---------------------------------- |
| `KnowledgeStore`   | CRUD items e relações              |
| `KnowledgeQuery`   | Queries estruturais e semânticas   |
| `KnowledgeIndexer` | Emite eventos para indexação async |

### 7.3 Eventos

| Evento                   | Significado               |
| ------------------------ | ------------------------- |
| `KnowledgeItemAdded`     | Item indexável criado     |
| `KnowledgeRelationAdded` | Relação estrutural criada |

### 7.4 Regras

- Sempre `SourceReference` em items.
- `confidence` obrigatório em extrações IA.
- Baixa confiança → revisão humana antes de canonical.

---

## 8. Bounded Context: Intent Engine

**Pacote:** `src/atlas/intent_engine/domain/`  
**Status:** ⬜ **Scaffold**

### 8.1 Modelo tático

| Concepto            | Tipo      | Descrição                                                |
| ------------------- | --------- | -------------------------------------------------------- |
| `Intent`            | Entity/AR | Objectivo humano declarado                               |
| `ArchitecturalGoal` | Entity    | Meta derivada (circulação, hierarquia, materialidade, …) |

### 8.2 Ports

| Port               | Responsabilidade                                            |
| ------------------ | ----------------------------------------------------------- |
| `IntentRepository` | Persistência intents                                        |
| `IntentDecomposer` | Decomposição objectivo → goals (port — impl via AI Gateway) |

### 8.3 Eventos

| Evento                     | Significado             |
| -------------------------- | ----------------------- |
| `IntentDeclared`           | Objectivo registado     |
| `ArchitecturalGoalDerived` | Goal derivado de intent |

---

## 9. Bounded Context: Design Language

**Pacote:** `src/atlas/design_language/domain/`  
**Status:** ⬜ **Scaffold**

| Concepto                 | Tipo         |
| ------------------------ | ------------ |
| `DesignLanguageProfile`  | Entity       |
| `LanguageInterpretation` | Value Object |

| Port                        | Responsabilidade         |
| --------------------------- | ------------------------ |
| `DesignLanguageRepository`  | Catálogo de linguagens   |
| `DesignLanguageInterpreter` | Interpretação contextual |

| Evento                  | Significado                   |
| ----------------------- | ----------------------------- |
| `DesignLanguageApplied` | Linguagem aplicada ao projeto |

---

## 10. Bounded Context: Reasoning & Planning

**Pacote:** `src/atlas/reasoning/domain/`  
**Status:** ⬜ **Scaffold** — conceitos TBD

Consome goals, constraints e knowledge via **ports** e **eventos** — nunca import directo de outros domínios.

---

## 11. Platform: Human Actors

**Pacote:** `src/platform/human_actors/domain/`  
**Status:** ⬜ **Scaffold** (`ActorId` existe no shared kernel)

| Concepto                | Tipo                                                   |
| ----------------------- | ------------------------------------------------------ |
| `HumanActor`            | Entity — name, email, roles, studio affiliation        |
| `AuthorshipAttribution` | VO (hoje em Project Brain — migrar/ref shared pattern) |

| Serviço           | Responsabilidade                                                      |
| ----------------- | --------------------------------------------------------------------- |
| `AuthorshipGuard` | Hoje em Project Brain; target: serviço partilhado ou duplicado por BC |

| Port                   | Responsabilidade |
| ---------------------- | ---------------- |
| `HumanActorRepository` | CRUD actores     |

---

## 12. Platform: Workflow

**Pacote:** `src/platform/workflow/domain/`  
**Status:** ⬜ **Scaffold** (estado hoje **em** `ProjectBrain.WorkflowState`)

### 12.1 Decisão de modelagem

| Estado actual                    | Estado alvo (C4)                                    |
| -------------------------------- | --------------------------------------------------- |
| `WorkflowState` no Project Brain | Extrair `WorkflowGatekeeper` para platform/workflow |
| Gates inline no agregado         | Serviço de domínio dedicado (ADR-0016)              |

| Serviço              | Responsabilidade                               |
| -------------------- | ---------------------------------------------- |
| `WorkflowGatekeeper` | Valida transições KNOWLEDGE → … → PRESENTATION |

| Evento                 | Significado                       |
| ---------------------- | --------------------------------- |
| `ProjectStageAdvanced` | Estágio avançado (platform-level) |
| `ProjectStageBlocked`  | Gate rejeitado                    |
| `ProjectCompleted`     | Pipeline concluído                |

---

## 13. Platform: Knowledge Repository + Office Memory

**Pacote:** `src/platform/knowledge_repository/domain/`  
**Status:** ⬜ **Scaffold**

| Concepto          | Tipo        | Exemplos               |
| ----------------- | ----------- | ---------------------- |
| `RepositoryEntry` | Entity base | Metadados + versioning |
| `LessonLearned`   | Entity      | Pós-project insight    |
| `FailureRecord`   | Entity      | Erro documentado       |
| `BestPractice`    | Entity      | Metodologia validada   |

**Regras:** firm-scoped; append-only; failures são first-class.

| Port                      | Responsabilidade         |
| ------------------------- | ------------------------ |
| `KnowledgeRepositoryPort` | CRUD entries versionados |

---

## 14. Platform: Genome (×7 domínios)

**Pacotes:** `src/platform/genome/{spatial,material,lighting,composition,experience,construction,brand}/domain/`  
**Status:** ⬜ **Scaffold**

| Concepto          | Tipo               |
| ----------------- | ------------------ |
| `GenomePrinciple` | Entity por domínio |

| Domínio      | Exemplos de princípios         |
| ------------ | ------------------------------ |
| Spatial      | Proporção, hierarquia espacial |
| Material     | Paleta, acabamentos            |
| Lighting     | Cenários, intensidade          |
| Composition  | Ritmo, eixo                    |
| Experience   | Jornada visitante              |
| Construction | Sistemas construtivos          |
| Brand        | Identidade espacial de marca   |

| Evento                   | Significado                    |
| ------------------------ | ------------------------------ |
| `GenomePrincipleLearned` | Princípio aprovado por humanos |

---

## 15. Engine: Design Critic

**Pacote:** `src/design_critic/domain/`  
**Status:** ⬜ **Scaffold**

| Concepto            | Tipo                                        |
| ------------------- | ------------------------------------------- |
| `Critique`          | Aggregate Root                              |
| `EvaluationFinding` | Entity — dimensão, severidade, recomendação |

**Regra:** advisory only — não bloqueia pipeline except via revisão humana.

| Port                 | Responsabilidade                  |
| -------------------- | --------------------------------- |
| `CritiqueRepository` | Persistência críticas             |
| `CritiqueEvaluator`  | Avaliação (impl chama AI Gateway) |

| Evento              | Significado                           |
| ------------------- | ------------------------------------- |
| `CritiquePublished` | Crítica disponível para Project Brain |

---

## 16. Engine: ORION

**Pacote:** `src/orion/domain/`  
**Status:** ⬜ **Scaffold**

| Concepto               | Tipo   |
| ---------------------- | ------ |
| `ParametricDefinition` | Entity |
| `OptimizationRun`      | Entity |

| Port                      | Responsabilidade                 |
| ------------------------- | -------------------------------- |
| `ParametricExecutionPort` | Execução Grasshopper/paramétrica |

| Evento                         | Significado                      |
| ------------------------------ | -------------------------------- |
| `ParametricExecutionCompleted` | Estratégia paramétrica concluída |

---

## 17. Engine: NEXUS

**Pacote:** `src/nexus/domain/`  
**Status:** ⬜ **Scaffold** (parcialmente duplicado em Project Brain)

| Concepto            | Owner actual       | Owner alvo                          |
| ------------------- | ------------------ | ----------------------------------- |
| `GeometryReference` | Project Brain VO   | Registo via NEXUS; referência no PB |
| `ExecutionEngine`   | Project Brain enum | NEXUS domain                        |

| Port                    | Responsabilidade                  |
| ----------------------- | --------------------------------- |
| `GeometryExecutionPort` | Adapters Rhino, Revit, Blender, … |

| Evento                        | Significado                                  |
| ----------------------------- | -------------------------------------------- |
| `GeometryReferenceRegistered` | Hoje emitido pelo PB — reconciliar ownership |

---

## 18. Engine: LUMEN

**Pacote:** `src/lumen/domain/`  
**Status:** ⬜ **Scaffold**

| Concepto              | Tipo   |
| --------------------- | ------ |
| `RenderJob`           | Entity |
| `PresentationPackage` | Entity |

| Evento                   | Significado                |
| ------------------------ | -------------------------- |
| `VisualizationCompleted` | Render concluído           |
| `PresentationGenerated`  | Pacote apresentação pronto |

---

## 19. AI Gateway

**Pacote:** `src/ai_gateway/` — **sem camada de domínio**

Gateway técnico isolado (ADR-0014). Domínio nunca importa. Use cases invocam via ports de application/infrastructure.

---

## 20. Catálogo unificado de eventos (Bible Ch. 18)

| Evento                         | Contexto publicador      | Consumidores típicos | Status |
| ------------------------------ | ------------------------ | -------------------- | ------ |
| `ProjectBrainCreated`          | Project Brain            | Studio Brain, audit  | ✅     |
| `DocumentRegistered`           | Project Brain            | Knowledge Model      | ✅     |
| `DocumentIngested`             | Project Brain / KM       | Indexers             | ⬜     |
| `KnowledgeItemAdded`           | Knowledge Model          | Vector/graph infra   | ⬜     |
| `KnowledgeRelationAdded`       | Knowledge Model          | Graph infra          | ⬜     |
| `IntentDeclared`               | Intent Engine            | Project Brain ref    | ⬜     |
| `ArchitecturalGoalDerived`     | Intent Engine            | Reasoning            | ⬜     |
| `DesignLanguageApplied`        | Design Language          | Project Brain ref    | ⬜     |
| `DecisionRecorded`             | Project Brain            | Audit, KR            | ✅     |
| `ConstraintAdded`              | Project Brain            | Design Critic        | ✅     |
| `WorkflowAdvanced`             | Project Brain            | Workflow, engines    | ✅     |
| `ProjectStageBlocked`          | Project Brain            | Observability        | ✅     |
| `CritiquePublished`            | Design Critic            | Project Brain ref    | ⬜     |
| `GenomePrincipleLearned`       | Genome / Studio          | Studio Brain         | ⬜     |
| `ProjectCompleted`             | Project Brain / Workflow | Studio, KR, Genome   | ⬜     |
| `ParametricExecutionCompleted` | ORION                    | NEXUS                | ⬜     |
| `GeometryReferenceRegistered`  | Project Brain / NEXUS    | LUMEN                | ✅     |
| `VisualizationCompleted`       | LUMEN                    | Presentation         | ⬜     |
| `PresentationGenerated`        | LUMEN                    | Delivery             | ⬜     |

---

## 21. Matriz de implementação

| Bounded Context      | Agregado(s)  | Domínio | Aplicação | Infra | API |
| -------------------- | ------------ | ------- | --------- | ----- | --- |
| **Project Brain**    | ProjectBrain | ✅      | ✅        | ✅    | ✅  |
| Studio Brain         | StudioBrain  | ⬜      | ⬜        | ⬜    | ⬜  |
| Knowledge Model      | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| Intent Engine        | Intent       | ⬜      | ⬜        | ⬜    | ⬜  |
| Design Language      | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| Reasoning            | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| Human Actors         | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| Workflow             | —            | ⬜*     | ⬜        | ⬜    | ⬜  |
| Knowledge Repository | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| Genome ×7            | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| Design Critic        | Critique     | ⬜      | ⬜        | ⬜    | ⬜  |
| ORION                | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| NEXUS                | —            | ⬜      | ⬜        | ⬜    | ⬜  |
| LUMEN                | —            | ⬜      | ⬜        | ⬜    | ⬜  |

\* Workflow parcialmente modelado dentro de Project Brain.

---

## 22. Fases de implementação do domínio

### Fase D1 — Completar Project Brain (próximo)

- VOs de referência: Knowledge, Intent, Repository, Genome, Design Language, Human Actors
- Extrair `WorkflowGatekeeper` para serviço dedicado
- Eventos: `ProjectCompleted`, `ProjectArchived`
- ADR por facet extension se necessário

### Fase D2 — Platform core

- `HumanActor` + `HumanActorRepository`
- `StudioBrain` aggregate
- Decisão formal workflow ownership (ADR)

### Fase D3 — ATLAS cognitivo

- Knowledge Model → Intent Engine → Design Language (ordem de dependência)
- Integração exclusiva via refs no Project Brain + eventos

### Fase D4 — Engines

- Design Critic → ORION → NEXUS (reconciliar GeometryReference) → LUMEN

### Fase D5 — Firm memory & learning

- Knowledge Repository + Genome ×7
- Eventos de aprendizagem pós-projeto

**Cada fase exige:** ADR Accepted → domínio puro → testes unitários → application → infrastructure.

---

## 23. Diagrama do agregado Project Brain (implementado)

```mermaid
classDiagram
    class ProjectBrain {
        +ProjectId id
        +ProjectIdentity identity
        +ClientReference client
        +WorkflowState workflow
        +BrandProfile brand
        +register_document()
        +record_decision()
        +add_constraint()
        +advance_workflow_stage()
    }

    class Document
    class Decision
    class Constraint
    class Task
    class Meeting
    class GeometryReference

    ProjectBrain "1" *-- "many" Document
    ProjectBrain "1" *-- "many" Decision
    ProjectBrain "1" *-- "many" Constraint
    ProjectBrain "1" *-- "many" Task
    ProjectBrain "1" *-- "many" Meeting
    ProjectBrain "1" *-- "many" GeometryReference

    ProjectBrain ..> AuthorshipGuard : uses
    ProjectBrain ..> ProjectBrainRepository : port
```

---

## 24. Governança da modelagem

| Regra                      | Acção                                     |
| -------------------------- | ----------------------------------------- |
| Novo agregado              | ADR + revisão arquitectura                |
| Novo evento cross-BC       | Registar no catálogo §20                  |
| Novo branded ID            | Adicionar em `shared/domain/types/ids.py` |
| Import cross-BC no domínio | **Proibido** — import-linter CI           |
| Alteração Constitution     | Aprovação CTO + ADR                       |

---

## 25. Referências

| Documento                                                  | Papel                                   |
| ---------------------------------------------------------- | --------------------------------------- |
| [Domain Architecture](architecture/DOMAIN_ARCHITECTURE.md) | Referência camada domínio Project Brain |
| [PRODUCT_VISION.md](PRODUCT_VISION.md)                     | Visão de produto                        |
| [ROADMAP_2_0.md](ROADMAP_2_0.md)                           | Sequência de releases                   |
| [adr/README.md](../adr/README.md)                          | Decisões arquitecturais                 |

---

## Histórico do Documento

| Versão | Data       | Alterações                                                   |
| ------ | ---------- | ------------------------------------------------------------ |
| 1.0    | 2026-07-23 | Modelagem completa da plataforma — Software Architect Sénior |
