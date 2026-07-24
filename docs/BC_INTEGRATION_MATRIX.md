# Matriz de Integração entre Bounded Contexts — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                                 |
| ----------------------------- | ----------------------------------------------------- |
| **Versão**                    | 1.1                                                   |
| **Status**                    | Ativo                                                 |
| **Tipo**                      | Validação arquitectural — integrações inter-contextos |
| **Arquitetura de referência** | v1.0 (congelada)                                      |
| **Owner**                     | Enterprise Architecture                               |
| **Última revisão**            | 2026-07-23 (revalidação código)                       |
| **Audiência**                 | Arquitetos, engenharia sénior, security, SRE          |

**Referências:** [Domain Model](DOMAIN_MODEL.md) · [Capability Map](CAPABILITY_MAP.md) · [C4 Level 3 — Components](c4/03-components.md) · [C4 Level 4 — Code Organization](c4/04-code-organization.md) · [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) · [ADR-0018](../adr/0018-geometry-references-not-domain-geometry.md)

**Regra inviolável:** Nenhum bounded context pode importar ou conhecer **entidades internas** de outro contexto. Apenas: **branded IDs** (shared kernel), **eventos de domínio** (payload mínimo), **ports** declarados no consumidor, e **VOs de referência** imutáveis no agregado dono.

---

## 1. Sumário executivo da validação

| Dimensão                                  | Veredito           | Evidência                                                                     |
| ----------------------------------------- | ------------------ | ----------------------------------------------------------------------------- |
| **Isolamento de domínio (código actual)** | ✅ **CONFORME**    | Apenas `atlas/project_brain` implementado; zero imports cross-BC em `domain/` |
| **Import-linter CI**                      | 🟡 **PARCIAL**     | Proíbe `ai_gateway` e `atlas → design_critic`; expandir em Sprint 3           |
| **Integrações runtime cross-BC**          | ⬜ **NÃO ACTIVAS** | `EventCollector` recolhe eventos; bus dispatch = Sprint 3 (v1.2)              |
| **Modelagem de referências**              | 🟡 **PARCIAL**     | VOs planeados (Knowledge, Intent, Genome, …) ainda não no agregado            |
| **Ownership ambíguo**                     | ⚠️ **3 DÍVIDAS**   | Workflow, AuthorshipGuard, GeometryReference — ver §6                         |
| **Catálogo de integrações**               | ✅ **COMPLETO**    | 42 fluxos modelados abaixo                                                    |

**Conclusão:** A arquitectura **proíbe correctamente** acoplamento de entidades entre contextos. As integrações planeadas seguem **eventos + ACL + ports**. Antes de activar mensageria (v1.2), resolver ownership pendente e implementar ACL handlers por par origem→destino.

---

## 2. Princípios de integração

| Princípio                      | Implementação                                                                                 |
| ------------------------------ | --------------------------------------------------------------------------------------------- |
| **Sem entidades estrangeiras** | Consumidor traduz evento/port payload → VOs locais ou refs (`ProjectId`, `KnowledgeScopeRef`) |
| **Escrita cross-BC**           | Exclusivamente via **eventos** + handler no BC destino                                        |
| **Leitura cross-BC**           | Via **port de query** na camada application/infrastructure + **ACL**                          |
| **Shared kernel mínimo**       | `shared/domain/` — building blocks + branded IDs; **não** agregados partilhados               |
| **AI Gateway**                 | Fronteira técnica; nunca BC de negócio; domínio proibido importar                             |
| **Idempotência**               | Handlers usam `(event_id, aggregate_id)` ou estado derivado idempotente                       |
| **Consistência**               | Forte **intra-agregado**; **eventual** inter-contextos (ADR-0013)                             |

### Tipos de integração (DDD Context Map)

| Tipo                      | Uso na plataforma                                                    |
| ------------------------- | -------------------------------------------------------------------- |
| **Customer-Supplier**     | Upstream publica eventos; downstream consome via ACL                 |
| **Conformist**            | Consumidor adopta schema de evento upstream sem transformação pesada |
| **Published Language**    | Branded IDs + nomes de eventos estáveis no shared/event contracts    |
| **Anti-Corruption Layer** | Handler/adaptador no **consumidor** traduz payload externo           |
| **Open Host Service**     | Ports de query expostos via application layer (não REST inter-BC)    |
| **Shared Kernel**         | Apenas `shared/domain/` — restrito                                   |

---

## 3. Legenda da matriz

| Coluna                    | Significado                                                  |
| ------------------------- | ------------------------------------------------------------ |
| **Sincronismo**           | Caminho síncrono permitido/planeado (ports, gates, queries)  |
| **Assíncrono**            | Caminho via event bus — **padrão alvo cross-BC**             |
| **Idempotência**          | Obrigatória / Recomendada / N/A                              |
| **Garantias**             | Consistência e entrega                                       |
| **Ownership**             | Agregado/dado canónico                                       |
| **ACL necessária**        | Sim / Não — se o consumidor precisa traduzir payload externo |
| **Anti Corruption Layer** | Classe/handler concreto no pacote **consumidor**             |
| **Estado**                | ✅ implementado · 🟡 parcial · ⬜ planeado                   |

---

## 4. Matriz completa de integrações

### 4.0 Matriz master unificada (todas as colunas)

| ID      | Contexto Origem          | Contexto Destino     | Tipo integração    | Evento                         | Port                        | Adapter                           | Sincronismo | Assíncrono | Idempotência | Garantias                | Ownership                     | ACL necessária | Anti Corruption Layer               | Riscos                     |
| ------- | ------------------------ | -------------------- | ------------------ | ------------------------------ | --------------------------- | --------------------------------- | ----------- | ---------- | ------------ | ------------------------ | ----------------------------- | -------------- | ----------------------------------- | -------------------------- |
| INT-001 | Project Brain            | Knowledge Model      | Customer-Supplier  | `DocumentRegistered`           | —                           | `DocumentRegisteredHandler`       | Não         | Sim        | Obrigatória  | At-least-once → eventual | `Document`→PB; ingestão→KM    | Sim            | `ProjectBrainEventACL` (KM)         | Duplicar ingestão          |
| INT-002 | Knowledge Model          | Project Brain        | Customer-Supplier  | `KnowledgeItemAdded`           | —                           | `KnowledgeItemAddedHandler`       | Não         | Sim        | Obrigatória  | Eventual                 | `KnowledgeItem`→KM; ref→PB    | Sim            | `KnowledgeItemAddedHandler` (PB)    | Ref stale; constraint auto |
| INT-003 | Knowledge Model          | Project Brain        | Customer-Supplier  | `DocumentIngested`*            | —                           | `DocumentIngestedHandler`         | Não         | Sim        | Obrigatória  | Eventual                 | Status→PB `Document`          | Sim            | `DocumentIngestedHandler` (PB)      | Status divergente          |
| INT-004 | Intent Engine            | Project Brain        | Customer-Supplier  | `IntentDeclared`               | —                           | `IntentDeclaredHandler`           | Não         | Sim        | Obrigatória  | Eventual                 | `Intent`→IE; ref→PB           | Sim            | `IntentDeclaredHandler` (PB)        | Ref órfã                   |
| INT-005 | Intent Engine            | Project Brain        | Customer-Supplier  | `ArchitecturalGoalDerived`     | —                           | `GoalDerivedHandler`              | Não         | Sim        | Obrigatória  | Eventual                 | `Goal`→IE; ref→PB             | Sim            | `GoalDerivedHandler` (PB)           | Goals órfãos               |
| INT-006 | Design Language          | Project Brain        | Customer-Supplier  | `DesignLanguageApplied`        | —                           | `DesignLanguageAppliedHandler`    | Não         | Sim        | Obrigatória  | Eventual                 | Profile→DL; ref→PB            | Sim            | `DesignLanguageAppliedHandler` (PB) | Perfil errado              |
| INT-007 | Design Critic            | Project Brain        | Customer-Supplier  | `CritiquePublished`            | —                           | `CritiquePublishedHandler`        | Não         | Sim        | Obrigatória  | Eventual                 | `Critique`→DC; ref→PB         | Sim            | `CritiquePublishedHandler` (PB)     | Embutir findings PB        |
| INT-008 | NEXUS                    | Project Brain        | Customer-Supplier  | `GeometryReferenceRegistered`  | —                           | `GeometryRefHandler`              | Não         | Sim        | Obrigatória  | Eventual                 | Ref→NEXUS origina; PB regista | Sim            | `GeometryRefHandler` (PB)           | Ownership invertido hoje   |
| INT-009 | Project Brain            | Studio Brain         | Customer-Supplier  | `ProjectBrainCreated`          | —                           | `ProjectLinkedHandler`            | Não         | Sim        | Obrigatória  | Eventual                 | PB→PB; índice→SB              | Sim            | `StudioBrainEventACL`               | Studio sem projecto        |
| INT-010 | Project Brain / Workflow | Studio Brain         | Customer-Supplier  | `ProjectCompleted`*            | —                           | `ProjectCompletedInStudioHandler` | Não         | Sim        | Obrigatória  | Eventual                 | Lifecycle→PB; arquivo→SB      | Sim            | `StudioBrainEventACL`               | Complete antes gates       |
| INT-011 | Project Brain            | Design Critic        | Customer-Supplier  | `ConstraintAdded`              | —                           | `ConstraintAddedHandler`          | Não         | Sim        | Obrigatória  | Eventual                 | `Constraint`→PB               | Sim            | `ConstraintEvaluationACL` (DC)      | Eval incompleta            |
| INT-012 | Project Brain            | Design Critic        | Customer-Supplier  | `WorkflowAdvanced`             | —                           | `WorkflowAdvancedHandler`         | Não         | Sim        | Recomendada  | Eventual                 | Workflow→PB                   | Sim            | `WorkflowTriggerACL` (DC)           | Trigger duplicado          |
| INT-013 | Project Brain            | Knowledge Repository | Customer-Supplier  | `DecisionRecorded`             | —                           | `DecisionRecordedHandler`         | Não         | Sim        | Obrigatória  | Eventual                 | `Decision`→PB                 | Sim            | `DecisionAuditACL` (KR)             | Audit duplicado            |
| INT-014 | Project Brain            | Workflow             | Customer-Supplier  | `WorkflowAdvanced`             | —                           | `WorkflowAdvancedHandler`         | Não         | Sim        | Recomendada  | Eventual                 | Transição→PB                  | Sim            | `WorkflowEventACL` (WF)             | WF inline no PB            |
| INT-015 | Project Brain            | Workflow             | Customer-Supplier  | `ProjectStageBlocked`          | —                           | Observability handler             | Não         | Sim        | Recomendada  | Eventual                 | Rejection→PB                  | Não            | —                                   | Ruído operacional          |
| INT-016 | Reasoning & Planning     | Project Brain        | Open Host (read)   | —                              | `ProjectBrainQueryPort`*    | ACL read adapter                  | Sim         | Não        | N/A          | Read snapshot            | Facts→PB                      | Sim            | `ProjectBrainReadACL` (RP)          | RP escreve decisão         |
| INT-020 | Design Language          | Intent Engine        | Customer-Supplier  | `DesignLanguageApplied`        | `DesignLanguageInterpreter` | App context adapter               | Sim         | Sim        | Recomendada  | Eventual                 | Profile→DL                    | Sim            | `LanguageContextACL` (IE)           | Acoplamento app            |
| INT-021 | Intent Engine            | Reasoning & Planning | Customer-Supplier  | `ArchitecturalGoalDerived`     | `ReasoningContextPort`      | `GoalFeedAdapter`                 | Sim         | Sim        | Obrigatória  | Eventual                 | Goals→IE                      | Sim            | `GoalFeedACL` (RP)                  | Goals stale                |
| INT-022 | Knowledge Model          | Reasoning & Planning | Customer-Supplier  | `KnowledgeRelationAdded`       | `KnowledgeQuery`            | Query ACL                         | Sim         | Sim        | Obrigatória  | Eventual                 | Graph→KM                      | Sim            | `KnowledgeQueryACL` (RP)            | Query pesada sync          |
| INT-023 | Reasoning & Planning     | ORION                | Customer-Supplier  | (plan artifact)                | `ParametricExecutionPort`   | ORION infra adapter               | Sim         | Sim        | Obrigatória  | At-least-once            | Plan→RP; exec→ORION           | Sim            | `ParametricPlanACL` (ORION)         | Exec sem gate              |
| INT-030 | ORION                    | NEXUS                | Customer-Supplier  | `ParametricExecutionCompleted` | `GeometryExecutionPort`     | `RhinoAdapter`                    | Sim         | Sim        | Obrigatória  | Eventual                 | Run→ORION; exec→NEXUS         | Sim            | `ParametricOutputACL` (NEXUS)       | Output inválido            |
| INT-031 | NEXUS                    | LUMEN                | Customer-Supplier  | `GeometryReferenceRegistered`  | `RenderExecutionPort`*      | LUMEN infra                       | Sim         | Sim        | Obrigatória  | Eventual                 | Ref→NEXUS/PB                  | Sim            | `GeometryRenderACL` (LUMEN)         | Ref inexistente            |
| INT-032 | LUMEN                    | Project Brain        | Customer-Supplier  | `VisualizationCompleted`       | —                           | `VisualizationCompletedHandler`   | Não         | Sim        | Recomendada  | Eventual                 | `RenderJob`→LUMEN             | Sim            | `VisualizationRefHandler` (PB)      | Metadata excessiva PB      |
| INT-033 | LUMEN                    | Presentation         | Customer-Supplier  | `PresentationGenerated`        | —                           | Notification handler              | Não         | Sim        | Recomendada  | Eventual                 | Package→LUMEN                 | Não            | —                                   | SLA entrega                |
| INT-040 | Studio Brain             | Knowledge Repository | Ownership interno  | —                              | `KnowledgeRepositoryPort`   | KR repository adapter             | Sim         | Não        | N/A          | ACID local               | Entry→KR; ref→SB              | Não            | —                                   | Confundir BC/sub-módulo    |
| INT-041 | Studio Brain             | Genome (×7)          | Ownership interno  | —                              | `GenomeRepositoryPort`      | Per-domain adapter                | Sim         | Não        | N/A          | ACID local               | Principle→Genome              | Não            | —                                   | 7 BCs divergentes          |
| INT-042 | Genome (×7)              | Studio Brain         | Customer-Supplier  | `GenomePrincipleLearned`       | —                           | `GenomePrincipleHandler`          | Não         | Sim        | Obrigatória  | Eventual                 | Principle→Genome              | Sim            | `GenomePrincipleHandler` (SB)       | Sem aprovação humana       |
| INT-043 | Studio Brain             | Project Brain        | Conformist (read)  | —                              | `ProjectBrainQueryPort`*    | Read-only ACL                     | Sim         | Não        | N/A          | Read-only                | State→PB                      | Sim            | `ProjectBrainReadACL` (SB)          | SB mutar projecto          |
| INT-044 | Workflow                 | Studio Brain         | Customer-Supplier  | —                              | `WorkflowPolicyPort`        | Policy read adapter               | Sim         | Não        | N/A          | Read-only                | Policies→SB                   | Sim            | `WorkflowPolicyACL` (WF)            | Gate sem policy            |
| INT-045 | Workflow                 | Project Brain        | Customer-Supplier  | —                              | `ProjectBrainGatePort`*     | `WorkflowGatekeeper`              | Sim         | Não        | N/A          | Forte na UC              | Gates→WF; state→PB            | Sim            | `WorkflowGatekeeperACL` (WF)        | Gate no agregado           |
| INT-046 | Human Actors             | Project Brain        | Open Host          | —                              | `HumanActorQueryPort`*      | HA infra / guard                  | Sim         | Não        | N/A          | Sync validation          | `HumanActor`→HA               | Sim            | `HumanActorACL` (PB)                | Guard duplicado            |
| INT-047 | Project Brain            | Knowledge Repository | Conformist (ref)   | —                              | `RepositoryReference` VO    | —                                 | Não         | Não        | N/A          | Ref only                 | Entry→KR                      | Não            | —                                   | Copiar entry               |
| INT-048 | Project Brain            | Genome (×7)          | Conformist (ref)   | —                              | `GenomeReference` VO        | —                                 | Não         | Não        | N/A          | Ref only                 | Principle→Genome              | Não            | —                                   | Embutir princípio          |
| INT-049 | Project Completed        | Knowledge Repository | Customer-Supplier  | `ProjectCompleted`*            | `KnowledgeRepositoryPort`   | `LessonExtractionHandler`         | Não         | Sim        | Obrigatória  | Eventual                 | Lesson→KR                     | Sim            | `LessonLearningACL` (KR)            | Auto-lesson                |
| INT-050 | Project Completed        | Genome (×7)          | Customer-Supplier  | `ProjectCompleted`*            | `GenomeLearningPort`        | Learning handler                  | Não         | Sim        | Obrigatória  | Eventual                 | Learning→Genome               | Sim            | `GenomeLearningACL`                 | Copiar projecto            |
| INT-060 | Project Brain            | Design Critic        | Open Host (read)   | —                              | `ProjectContextQueryPort`*  | `ProjectBrainReadACL`             | Sim         | Não        | N/A          | Snapshot                 | Facts→PB                      | Sim            | `ProjectBrainReadACL` (DC)          | Import entidade            |
| INT-061 | Knowledge Repository     | Design Critic        | Open Host (read)   | —                              | `KnowledgeRepositoryPort`   | KR read ACL                       | Sim         | Não        | N/A          | Read-only                | Entry→KR                      | Sim            | `KnowledgeRepositoryReadACL` (DC)   | Version leak               |
| INT-062 | NEXUS                    | Design Critic        | Open Host (read)   | —                              | `GeometryMetadataPort`*     | NEXUS metadata ACL                | Sim         | Não        | N/A          | Metadata only            | Geometry→engines              | Sim            | `NexusMetadataACL` (DC)             | Import mesh                |
| INT-070 | Knowledge Model          | AI Gateway           | Fronteira técnica  | —                              | `KnowledgeIndexer`          | `OpenAIKnowledgeIndexer`          | Sim         | Sim        | Obrigatória  | Best-effort              | Item→KM                       | Sim            | `AIResponseACL` (KM infra)          | LLM no domínio             |
| INT-071 | Intent Engine            | AI Gateway           | Fronteira técnica  | —                              | `IntentDecomposer`          | AI adapter                        | Sim         | Sim        | Obrigatória  | Best-effort              | Intent→IE                     | Sim            | `AIResponseACL` (IE infra)          | IA como autor              |
| INT-072 | Design Critic            | AI Gateway           | Fronteira técnica  | —                              | `CritiqueEvaluator`         | AI adapter                        | Sim         | Sim        | Recomendada  | Best-effort              | Critique→DC                   | Sim            | `AIResponseACL` (DC infra)          | Score opaco                |
| INT-073 | Design Language          | AI Gateway           | Fronteira técnica  | —                              | `DesignLanguageInterpreter` | AI adapter                        | Sim         | Não        | Recomendada  | Best-effort              | Profile→DL                    | Sim            | `AIResponseACL` (DL infra)          | Alucinação                 |
| INT-080 | Qualquer BC              | Event Bus            | Published Language | (todos)                        | `EventPublisherPort`*       | In-process → fila                 | Não         | Sim        | Obrigatória  | At-least-once; DLQ       | Schema por publisher          | Sim            | `EventSerializationACL`             | Perda em crash             |
| INT-081 | Qualquer BC              | Persistência         | Local intra-BC     | —                              | `*Repository`               | SQLite/Postgres                   | Sim         | Não        | N/A          | ACID                     | Agregado por BC               | Não            | —                                   | Repo partilhado            |
| INT-082 | API Presentation         | Project Brain        | Local intra-BC     | —                              | Use cases                   | FastAPI routes                    | Sim         | Não        | N/A          | Request/response         | PB aggregate                  | Não            | —                                   | DTO leak                   |

_\* Eventos planeados — registar em Domain Model §20._

### 4.1–4.7 Matriz detalhada por domínio

### 4.1 ATLAS — Project Brain como hub

| ID      | Origem                   | Destino              | Tipo              | Evento                        | Port (consumidor)        | Adapter                                | Sync    | Async   | Idempotência | Garantias                | Ownership                                               | ACL                                    | Riscos                                         | Estado  |
| ------- | ------------------------ | -------------------- | ----------------- | ----------------------------- | ------------------------ | -------------------------------------- | ------- | ------- | ------------ | ------------------------ | ------------------------------------------------------- | -------------------------------------- | ---------------------------------------------- | ------- |
| INT-001 | Project Brain            | Knowledge Model      | Customer-Supplier | `DocumentRegistered`          | — (handler KM)           | `DocumentRegisteredHandler` (KM infra) | Não     | **Sim** | Obrigatória  | At-least-once → eventual | `Document` → PB; ingestão → KM                          | **Sim** — `ProjectBrainEventACL`       | Duplicar ingestão; doc órfão sem handler       | ⬜      |
| INT-002 | Knowledge Model          | Project Brain        | Customer-Supplier | `KnowledgeItemAdded`          | — (handler PB)           | `KnowledgeItemAddedHandler`            | Não     | **Sim** | Obrigatória  | Eventual                 | `KnowledgeItem` → KM; `KnowledgeScopeRef` → PB          | **Sim** — actualiza só ref VO          | Extrair constraint sem humano; ref stale       | ⬜      |
| INT-003 | Knowledge Model          | Project Brain        | Customer-Supplier | `DocumentIngested`*           | —                        | `DocumentIngestedHandler`              | Não     | **Sim** | Obrigatória  | Eventual                 | Status ingestão → PB `Document`                         | **Sim**                                | Status divergente KM vs PB                     | ⬜      |
| INT-004 | Intent Engine            | Project Brain        | Customer-Supplier | `IntentDeclared`              | —                        | `IntentDeclaredHandler`                | Nó      | **Sim** | Obrigatória  | Eventual                 | `Intent` → IE; `IntentCollectionRef` → PB               | **Sim**                                | Ref sem intent canónico                        | ⬜      |
| INT-005 | Intent Engine            | Project Brain        | Customer-Supplier | `ArchitecturalGoalDerived`    | —                        | `GoalDerivedHandler`                   | Não     | **Sim** | Obrigatória  | Eventual                 | `ArchitecturalGoal` → IE; ref → PB                      | **Sim**                                | Goals órfãos                                   | ⬜      |
| INT-006 | Design Language          | Project Brain        | Customer-Supplier | `DesignLanguageApplied`       | —                        | `DesignLanguageAppliedHandler`         | Não     | **Sim** | Obrigatória  | Eventual                 | `DesignLanguageProfile` → DL; `DesignLanguageRef` → PB  | **Sim**                                | Perfil errado aplicado                         | ⬜      |
| INT-007 | Design Critic            | Project Brain        | Customer-Supplier | `CritiquePublished`           | —                        | `CritiquePublishedHandler`             | Não     | **Sim** | Obrigatória  | Eventual                 | `Critique` → DC; ref/summary → PB                       | **Sim**                                | PB armazenar finding interno (proibido)        | ⬜      |
| INT-008 | NEXUS                    | Project Brain        | Customer-Supplier | `GeometryReferenceRegistered` | —                        | `GeometryRefHandler`                   | Não     | **Sim** | Obrigatória  | Eventual                 | `GeometryReference` → **NEXUS origina; PB regista ref** | **Sim**                                | **Ownership actual invertido** (PB emite hoje) | 🟡      |
| INT-009 | Project Brain            | Studio Brain         | Customer-Supplier | `ProjectBrainCreated`         | —                        | `ProjectLinkedHandler`                 | Não     | **Sim** | Obrigatória  | Eventual                 | `ProjectBrain` → PB; índice → SB                        | **Sim**                                | Studio sem projecto                            | ⬜      |
| INT-010 | Project Brain / Workflow | Studio Brain         | Customer-Supplier | `ProjectCompleted`*           | —                        | `ProjectCompletedInStudioHandler`      | Não     | **Sim** | Obrigatória  | Eventual                 | Lifecycle → PB/WF; arquivo → SB                         | **Sim**                                | Complete antes de gates                        | ⬜      |
| INT-011 | Project Brain            | Design Critic        | Customer-Supplier | `ConstraintAdded`             | —                        | `ConstraintAddedHandler`               | Não     | **Sim** | Obrigatória  | Eventual                 | `Constraint` → PB                                       | **Sim** (DC traduz para contexto eval) | Avaliar sem constraint completa                | ⬜      |
| INT-012 | Project Brain            | Design Critic        | Customer-Supplier | `WorkflowAdvanced`            | —                        | `WorkflowAdvancedHandler`              | Não     | **Sim** | Recomendada  | Eventual                 | Workflow → PB                                           | **Sim**                                | Trigger duplicado de crítica                   | ⬜      |
| INT-013 | Project Brain            | Knowledge Repository | Customer-Supplier | `DecisionRecorded`            | —                        | `DecisionRecordedHandler` (KR audit)   | Não     | **Sim** | Obrigatória  | Eventual                 | `Decision` → PB                                         | **Sim**                                | Duplicar audit em KR                           | ⬜      |
| INT-014 | Project Brain            | Workflow             | Customer-Supplier | `WorkflowAdvanced`            | —                        | `WorkflowAdvancedHandler`              | Nó      | **Sim** | Recomendada  | Eventual                 | Transição → PB; policy → WF                             | **Sim**                                | WF inline no PB hoje                           | 🟡      |
| INT-015 | Project Brain            | Workflow             | Customer-Supplier | `ProjectStageBlocked`         | —                        | Observability handler                  | Não     | **Sim** | Recomendada  | Eventual                 | Gate rejection → PB                                     | Não (payload canónico)                 | Ruído operacional                              | ✅ emit |
| INT-016 | Reasoning & Planning     | Project Brain        | Customer-Supplier | (planos TBD)                  | `ProjectBrainQueryPort`* | ACL read adapter                       | **Sim** | Sim     | N/A leitura  | Read-your-writes local   | Planos → RP; facts → PB                                 | **Sim**                                | RP escrever decisão directamente               | ⬜      |

_\* Eventos/nomes planeados — registar em Domain Model §20 antes de implementar._

### 4.2 ATLAS — Cadeia cognitiva

| ID      | Origem               | Destino              | Tipo              | Evento                     | Port                        | Adapter                   | Sync    | Async   | Idempotência | Garantias     | Ownership                        | ACL     | Riscos                          | Estado |
| ------- | -------------------- | -------------------- | ----------------- | -------------------------- | --------------------------- | ------------------------- | ------- | ------- | ------------ | ------------- | -------------------------------- | ------- | ------------------------------- | ------ |
| INT-020 | Design Language      | Intent Engine        | Customer-Supplier | `DesignLanguageApplied`    | `DesignLanguageInterpreter` | App-layer context + event | **Sim** | Sim     | Recomendada  | Eventual      | Perfil → DL; decomposição → IE   | **Sim** | Acoplamento app-layer excessivo | ⬜     |
| INT-021 | Intent Engine        | Reasoning & Planning | Customer-Supplier | `ArchitecturalGoalDerived` | `ReasoningContextPort`      | `GoalFeedAdapter`         | **Sim** | **Sim** | Obrigatória  | Eventual      | Goals → IE                       | **Sim** | Reasoning com goals stale       | ⬜     |
| INT-022 | Knowledge Model      | Reasoning & Planning | Customer-Supplier | `KnowledgeRelationAdded`   | `KnowledgeQuery`            | Query ACL                 | **Sim** | **Sim** | Obrigatória  | Eventual      | Graph → KM                       | **Sim** | Query pesada sync               | ⬜     |
| INT-023 | Reasoning & Planning | ORION                | Customer-Supplier | (derived plan)             | `ParametricExecutionPort`   | ORION infra adapter       | **Sim** | **Sim** | Obrigatória  | At-least-once | Plan artifact → RP; exec → ORION | **Sim** | Executar sem gate workflow      | ⬜     |

### 4.3 Engines — Pipeline de execução

| ID      | Origem | Destino        | Tipo              | Evento                         | Port                    | Adapter                         | Sync    | Async   | Idempotência | Garantias | Ownership                               | ACL     | Riscos                      | Estado |
| ------- | ------ | -------------- | ----------------- | ------------------------------ | ----------------------- | ------------------------------- | ------- | ------- | ------------ | --------- | --------------------------------------- | ------- | --------------------------- | ------ |
| INT-030 | ORION  | NEXUS          | Customer-Supplier | `ParametricExecutionCompleted` | `GeometryExecutionPort` | `RhinoAdapter`, `RevitAdapter`  | **Sim** | **Sim** | Obrigatória  | Eventual  | `OptimizationRun` → ORION; exec → NEXUS | **Sim** | Output paramétrico inválido | ⬜     |
| INT-031 | NEXUS  | LUMEN          | Customer-Supplier | `GeometryReferenceRegistered`  | `RenderExecutionPort`*  | LUMEN infra                     | **Sim** | **Sim** | Obrigatória  | Eventual  | Ref → NEXUS/PB                          | **Sim** | Render de ref inexistente   | ⬜     |
| INT-032 | LUMEN  | Project Brain  | Customer-Supplier | `VisualizationCompleted`       | —                       | `VisualizationCompletedHandler` | Não     | **Sim** | Recomendada  | Eventual  | `RenderJob` → LUMEN; ref → PB           | **Sim** | Metadados render no PB      | ⬜     |
| INT-033 | LUMEN  | (Presentation) | Customer-Supplier | `PresentationGenerated`        | —                       | Notification handler            | Não     | **Sim** | Recomendada  | Eventual  | `PresentationPackage` → LUMEN           | Não     | Entrega fora de SLA         | ⬜     |

### 4.4 Platform — Escritório, workflow, actores

| ID      | Origem            | Destino              | Tipo                  | Evento                   | Port                                      | Adapter                   | Sync    | Async   | Idempotência | Garantias              | Ownership                             | ACL                        | Riscos                         | Estado |
| ------- | ----------------- | -------------------- | --------------------- | ------------------------ | ----------------------------------------- | ------------------------- | ------- | ------- | ------------ | ---------------------- | ------------------------------------- | -------------------------- | ------------------------------ | ------ |
| INT-040 | Studio Brain      | Knowledge Repository | **Ownership interno** | —                        | `KnowledgeRepositoryPort`                 | KR repository adapter     | **Sim** | Não     | N/A          | Forte local            | `RepositoryEntry` → KR; SB holds ref  | Não (mesmo aggregate firm) | Confundir BC com sub-módulo    | ⬜     |
| INT-041 | Studio Brain      | Genome (×7)          | **Ownership interno** | —                        | `GenomeRepositoryPort`                    | Per-domain adapter        | **Sim** | Não     | N/A          | Forte local            | `GenomePrinciple` → Genome            | Não                        | 7 BCs divergentes              | ⬜     |
| INT-042 | Genome (×7)       | Studio Brain         | Customer-Supplier     | `GenomePrincipleLearned` | —                                         | `GenomePrincipleHandler`  | Não     | **Sim** | Obrigatória  | Eventual               | Princípio → Genome; índice → SB       | **Sim**                    | Princípio sem aprovação humana | ⬜     |
| INT-043 | Studio Brain      | Project Brain        | Conformist (refs)     | —                        | `ProjectBrainQueryPort`*                  | Read-only ACL             | **Sim** | Não     | N/A          | Read-only              | Project state → PB                    | **Sim**                    | SB mutar projecto              | ⬜     |
| INT-044 | Workflow          | Studio Brain         | Customer-Supplier     | —                        | `WorkflowPolicyPort`                      | Policy read adapter       | **Sim** | Não     | N/A          | Read-only              | Policies → SB                         | **Sim**                    | Gate sem policy office         | ⬜     |
| INT-045 | Workflow          | Project Brain        | Customer-Supplier     | —                        | `ProjectBrainRepository` / gate port      | `WorkflowGatekeeper`      | **Sim** | Não*    | N/A          | Forte na transacção UC | Gates → WF service; state → PB        | **Sim**                    | Lógica gate no agregado hoje   | 🟡     |
| INT-046 | Human Actors      | Project Brain        | Open Host + ACL       | —                        | `HumanActorQueryPort`*, `AuthorshipGuard` | HA infra / PB service     | **Sim** | Não     | N/A          | Sync validation        | `HumanActor` → HA; `ActorId` → shared | **Sim**                    | Guard duplicado no PB          | 🟡     |
| INT-047 | Project Brain     | Knowledge Repository | Conformist (refs)     | —                        | `RepositoryReference` VO                  | N/A                       | Não     | Não     | N/A          | Ref only               | Entries → KR                          | Não                        | Copiar entry para PB           | ⬜     |
| INT-048 | Project Brain     | Genome (×7)          | Conformist (refs)     | —                        | `GenomeReference` VO                      | N/A                       | Não     | Não     | N/A          | Ref only               | Principles → Genome                   | Não                        | Embutir princípio no PB        | ⬜     |
| INT-049 | Project Completed | Knowledge Repository | Customer-Supplier     | `ProjectCompleted`*      | `KnowledgeRepositoryPort`                 | `LessonExtractionHandler` | Não     | **Sim** | Obrigatória  | Eventual               | Lessons → KR                          | **Sim**                    | Auto-lesson sem humano         | ⬜     |
| INT-050 | Project Completed | Genome (×7)          | Customer-Supplier     | `ProjectCompleted`*      | `GenomeLearningPort`                      | Learning handler          | Não     | **Sim** | Obrigatória  | Eventual               | Learning → Genome                     | **Sim**                    | Copiar projecto como princípio | ⬜     |

### 4.5 Design Critic — Leituras (ports + ACL)

| ID      | Origem               | Destino       | Tipo             | Evento | Port                       | Adapter               | Sync    | Async | Idempotência | Garantias     | Ownership          | ACL     | Riscos                          | Estado |
| ------- | -------------------- | ------------- | ---------------- | ------ | -------------------------- | --------------------- | ------- | ----- | ------------ | ------------- | ------------------ | ------- | ------------------------------- | ------ |
| INT-060 | Project Brain        | Design Critic | Open Host (read) | —      | `ProjectContextQueryPort`* | `ProjectBrainReadACL` | **Sim** | Não   | N/A          | Snapshot read | Facts → PB         | **Sim** | Import entidade PB              | ⬜     |
| INT-061 | Knowledge Repository | Design Critic | Open Host (read) | —      | `KnowledgeRepositoryPort`  | KR read ACL           | **Sim** | Não   | N/A          | Read-only     | Entries → KR       | **Sim** | Expor versioning interno        | ⬜     |
| INT-062 | NEXUS                | Design Critic | Open Host (read) | —      | `GeometryMetadataPort`*    | NEXUS metadata ACL    | **Sim** | Não   | N/A          | Metadata only | Geometry → engines | **Sim** | **Import geometria** (ADR-0018) | ⬜     |

### 4.6 Knowledge Model — Indexação e IA (fronteira técnica)

| ID      | Origem          | Destino    | Tipo                  | Evento | Port                         | Adapter                  | Sync    | Async   | Idempotência | Garantias           | Ownership     | ACL             | Riscos               | Estado |
| ------- | --------------- | ---------- | --------------------- | ------ | ---------------------------- | ------------------------ | ------- | ------- | ------------ | ------------------- | ------------- | --------------- | -------------------- | ------ |
| INT-070 | Knowledge Model | AI Gateway | **Fronteira técnica** | —      | `KnowledgeIndexer` (KM port) | `OpenAIKnowledgeIndexer` | **Sim** | **Sim** | Obrigatória  | Best-effort + retry | Items → KM    | **Sim** (infra) | Domínio chamar LLM   | ⬜     |
| INT-071 | Intent Engine   | AI Gateway | **Fronteira técnica** | —      | `IntentDecomposer`           | AI adapter               | **Sim** | **Sim** | Obrigatória  | Best-effort         | Intent → IE   | **Sim**         | IA como autor        | ⬜     |
| INT-072 | Design Critic   | AI Gateway | **Fronteira técnica** | —      | `CritiqueEvaluator`          | AI adapter               | **Sim** | **Sim** | Recomendada  | Best-effort         | Critique → DC | **Sim**         | Score opaco          | ⬜     |
| INT-073 | Design Language | AI Gateway | **Fronteira técnica** | —      | `DesignLanguageInterpreter`  | AI adapter               | **Sim** | Não     | Recomendada  | Best-effort         | Profile → DL  | **Sim**         | Alucinação linguagem | ⬜     |

### 4.7 Infraestrutura transversal (Supporting)

| ID      | Origem             | Destino       | Tipo               | Evento              | Port                  | Adapter                    | Sync    | Async   | Idempotência | Garantias          | Ownership                     | ACL                    | Riscos             | Estado |
| ------- | ------------------ | ------------- | ------------------ | ------------------- | --------------------- | -------------------------- | ------- | ------- | ------------ | ------------------ | ----------------------------- | ---------------------- | ------------------ | ------ |
| INT-080 | Qualquer BC        | Event Bus     | Published Language | Todos domain events | `EventPublisherPort`* | In-process bus → fila      | Nó      | **Sim** | Obrigatória  | At-least-once; DLQ | Event schema por BC publisher | **Sim** (serialização) | Perda evento crash | ⬜     |
| INT-081 | Qualquer BC        | Persistência  | Local              | —                   | `*Repository` ports   | SQLite / Postgres adapters | **Sim** | Não     | N/A          | ACID intra-BC      | Agregado por BC               | Não                    | Repo partilhado    | ✅ PB  |
| INT-082 | API (Presentation) | Project Brain | Local UC           | —                   | Use cases             | FastAPI routes             | **Sim** | Não     | N/A          | Request/response   | PB aggregate                  | Não (mesmo BC)         | DTO leak           | ✅     |

---

## 5. Anti-Corruption Layers — catálogo

Cada ACL vive no **pacote consumidor** (`infrastructure/acl/` ou `application/acl/`), nunca no publisher.

| ACL                            | BC consumidor   | Traduz de                                 | Para (local)                           |
| ------------------------------ | --------------- | ----------------------------------------- | -------------------------------------- |
| `ProjectBrainEventACL`         | Knowledge Model | `DocumentRegistered`                      | `KnowledgeScope` init / ingest command |
| `KnowledgeItemAddedHandler`    | Project Brain   | `KnowledgeItemAdded`                      | `KnowledgeScopeRef` update (IDs only)  |
| `IntentDeclaredHandler`        | Project Brain   | `IntentDeclared`                          | `IntentCollectionRef`                  |
| `DesignLanguageAppliedHandler` | Project Brain   | `DesignLanguageApplied`                   | `DesignLanguageRef`                    |
| `CritiquePublishedHandler`     | Project Brain   | `CritiquePublished`                       | `CritiqueRef` / summary VO             |
| `GeometryRefHandler`           | Project Brain   | `GeometryReferenceRegistered`             | `GeometryReference` VO (metadata)      |
| `ProjectBrainReadACL`          | Design Critic   | Query DTO                                 | `EvaluationContext` (DC domain)        |
| `NexusMetadataACL`             | Design Critic   | Engine metadata                           | Opaque ref — sem mesh                  |
| `StudioBrainEventACL`          | Studio Brain    | `ProjectBrainCreated`, `ProjectCompleted` | `ProjectLinkRef`                       |
| `GenomeLearningACL`            | Genome ×7       | `ProjectCompleted` + critique summary     | `GenomePrinciple` candidate            |
| `HumanActorACL`                | Project Brain   | `ActorId`                                 | Validação existência (futuro)          |
| `EventSerializationACL`        | Event Bus       | Domain event                              | Wire envelope + schema version         |

**Proibido em qualquer ACL:** instanciar `Document`, `Decision`, `Critique`, `Intent` de outro BC.

---

## 6. Dívidas arquitecturais e violações potenciais

| #    | Issue                      | Actual                                 | Alvo                                   | Risco                         | Acção                                        |
| ---- | -------------------------- | -------------------------------------- | -------------------------------------- | ----------------------------- | -------------------------------------------- |
| D-01 | **Workflow ownership**     | `WorkflowState` inside `ProjectBrain`  | `platform/workflow` + gate service     | Gates espalhados; WF BC vazio | ADR + extract `WorkflowGatekeeper` (Fase D1) |
| D-02 | **Authorship ownership**   | `AuthorshipGuard` in PB                | `platform/human_actors`                | Duplicação por BC             | Migrar guard; PB usa port                    |
| D-03 | **Geometry ownership**     | PB emite `GeometryReferenceRegistered` | NEXUS origina; PB consome evento       | Semântica engine errada       | Reconciliar INT-008 (Fase D4)                |
| D-04 | **Import-linter coverage** | 2 contratos                            | Matriz completa atlas↔platform↔engines | Import acidental              | Expandir contratos Sprint 3                  |
| D-05 | **Reasoning → PB write**   | C4 menciona "writes plan artifacts"    | Apenas eventos/sugestões               | IA como autor                 | Human must author decisions                  |

### Validação código actual (`src/`) — 2026-07-23

```
✅ domain/ atlas/project_brain — zero imports cross-BC (grep validado)
✅ domain/ — zero imports ai_gateway
✅ platform/, design_critic/, orion/, nexus/, lumen/ — scaffold vazio; sem imports atlas
✅ shared/domain/types/ids.py — apenas branded IDs (permitido shared kernel)
🟡 WorkflowState, GeometryReference, AuthorshipGuard — temp. no PB (ownership target)
⬜ Event bus — não wired; integrações runtime cross-BC inactivas
✅ import-linter pyproject.toml — proíbe ai_gateway + atlas→design_critic
```

**Regra entidades:** Nenhum ficheiro em `domain/` instancia ou importa `Document`, `Decision`, `Critique`, `Intent`, `KnowledgeItem` de outro pacote BC.

---

## 7. Regras de idempotência e garantias

| Padrão                  | Regra                                                                            |
| ----------------------- | -------------------------------------------------------------------------------- |
| **Handler idempotente** | `ProcessedEventStore` ou natural key (`project_id` + `document_id` + event type) |
| **Ref updates**         | Set/add by ID — reaplicar evento não altera estado                               |
| **Entrega**             | Fase 1: in-process sync dispatch · Fase 2: fila at-least-once + DLQ              |
| **Ordering**            | Por aggregate ID partition key; sem ordering global                              |
| **Retry**               | Exponential backoff; poison → DLQ + alerta                                       |
| **Consistência**        | UC single-BC = transacção; cross-BC = saga implícita via eventos                 |

---

## 8. Diagrama completo de dependências entre contextos

### 8.1 Vista estratégica (Context Map)

```mermaid
flowchart TB
    subgraph shared [Shared Kernel]
        SK["shared/domain<br/>IDs + building blocks"]
    end

    subgraph atlas [ATLAS]
        PB["Project Brain<br/>(hub)"]
        KM["Knowledge Model"]
        IE["Intent Engine"]
        DL["Design Language"]
        RP["Reasoning & Planning"]
    end

    subgraph platform [Platform]
        SB["Studio Brain"]
        WF["Workflow"]
        HA["Human Actors"]
        KR["Knowledge Repository"]
        GM["Genome ×7"]
    end

    subgraph engines [Engines]
        DC["Design Critic"]
        OR["ORION"]
        NX["NEXUS"]
        LM["LUMEN"]
    end

    GW["AI Gateway<br/>(technical boundary)"]

    SK -.-> atlas & platform & engines

    PB -->|"INT-001 DocumentRegistered"| KM
    KM -->|"INT-002 KnowledgeItemAdded"| PB
    KM -->|"INT-003 DocumentIngested"| PB

    IE -->|"INT-004/005 Intent/Goals"| PB
    DL -->|"INT-006 DesignLanguageApplied"| PB
    DL -->|"INT-020 informs"| IE
    IE -->|"INT-021 goals"| RP
    KM -->|"INT-022 relations"| RP
    RP -->|"INT-023 plans"| OR

    PB -->|"INT-011/012 Constraint/Workflow"| DC
    DC -->|"INT-007 CritiquePublished"| PB
    DC -.->|"INT-060 read ACL"| PB
    DC -.->|"INT-061 read"| KR
    DC -.->|"INT-062 metadata"| NX

    PB -->|"INT-014/015 Workflow events"| WF
    WF -->|"INT-045 gates"| PB
    WF -.->|"INT-044 policies"| SB
    HA -->|"INT-046 authorship"| PB

    PB -->|"INT-009 Created"| SB
    PB -->|"INT-010 Completed"| SB
    SB -->|"INT-040/041 owns"| KR
    SB -->|"INT-041 owns"| GM
    GM -->|"INT-042 PrincipleLearned"| SB
    PB -->|"INT-047/048 refs"| KR
    PB -->|"INT-047/048 refs"| GM

    OR -->|"INT-030 ParametricCompleted"| NX
    NX -->|"INT-008 GeometryRef"| PB
    NX -->|"INT-031 GeometryRef"| LM
    LM -->|"INT-032 VisualizationCompleted"| PB

    KM & IE & DC & DL -.->|"INT-070–073 ports"| GW

    PB & KM & IE & DC & SB & OR & NX & LM -->|"INT-080 events"| BUS["Event Bus<br/>(v1.2)"]

    classDef hub fill:#1a365d,color:#fff
    classDef platform fill:#2d3748,color:#fff
    classDef engine fill:#744210,color:#fff
    classDef tech fill:#553c9a,color:#fff
    class PB hub
    class SB,WF,HA,KR,GM platform
    class DC,OR,NX,LM engine
    class GW,BUS tech
```

### 8.2 Vista de dependências de escrita (eventos)

```mermaid
flowchart LR
    direction TB

    subgraph publishers [Publicadores]
        P1[Project Brain]
        P2[Knowledge Model]
        P3[Intent Engine]
        P4[Design Language]
        P5[Design Critic]
        P6[NEXUS]
        P7[ORION]
        P8[LUMEN]
        P9[Genome]
        P10[Workflow]
    end

    subgraph consumers [Consumidores via ACL]
        C1[Project Brain]
        C2[Knowledge Model]
        C3[Studio Brain]
        C4[Design Critic]
        C5[NEXUS]
        C6[LUMEN]
        C7[Knowledge Repository]
        C8[Genome]
        C9[Workflow / Observability]
    end

    P1 -->|9 event types| C2 & C3 & C4 & C9
    P2 -->|3 event types| C1
    P3 -->|2 event types| C1
    P4 -->|1 event type| C1
    P5 -->|1 event type| C1
    P6 -->|1 event type| C1 & C6
    P7 -->|1 event type| C5
    P8 -->|2 event types| C1
    P9 -->|1 event type| C3
    P10 -->|2 event types| C3 & C7 & C8
```

### 8.3 Vista de dependências de leitura (ports sync — ACL obrigatória)

```mermaid
flowchart LR
    DC[Design Critic] -->|ProjectContextQueryPort| PB[Project Brain]
    DC -->|KnowledgeRepositoryPort| KR[Knowledge Repository]
    DC -->|GeometryMetadataPort| NX[NEXUS]
    RP[Reasoning] -->|KnowledgeQuery| KM[Knowledge Model]
    RP -->|ProjectBrainQueryPort| PB
    WF[Workflow] -->|WorkflowPolicyPort| SB[Studio Brain]
    WF -->|gate validation| PB
    PB -->|HumanActorQueryPort| HA[Human Actors]
    SB -->|ProjectBrainQueryPort read-only| PB
    IE[Intent Engine] -->|DesignLanguageInterpreter| DL[Design Language]
```

### 8.4 Matriz de adjacência (Origem → Destino)

Legenda: **E** = evento · **P** = port sync · **R** = ref VO only · **—** = sem integração directa

| Origem ↓ / Destino → | PB  | KM  | IE  | DL  | RP  | SB  | WF  | HA  | KR  | GM  | DC  | OR  | NX  | LM  |
| -------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Project Brain**    | —   | E   | R   | R   | P   | E   | E   | P   | R   | R   | E   | —   | R   | —   |
| **Knowledge Model**  | E   | —   | —   | —   | P   | —   | —   | —   | —   | —   | —   | —   | —   | —   |
| **Intent Engine**    | E   | —   | —   | P   | E   | —   | —   | —   | —   | —   | —   | —   | —   | —   |
| **Design Language**  | E   | —   | E   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   |
| **Reasoning**        | P   | P   | —   | —   | —   | —   | —   | —   | —   | —   | —   | P   | —   | —   |
| **Studio Brain**     | P   | —   | —   | —   | —   | —   | P   | —   | P   | P   | —   | —   | —   | —   |
| **Workflow**         | P   | —   | —   | —   | —   | P   | —   | —   | —   | —   | —   | —   | —   | —   |
| **Human Actors**     | P   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   |
| **Knowledge Repo**   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | P   | —   | —   | —   |
| **Genome**           | —   | —   | —   | —   | —   | E   | —   | —   | —   | —   | —   | —   | —   | —   |
| **Design Critic**    | E   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   |
| **ORION**            | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | E   | —   |
| **NEXUS**            | E   | —   | —   | —   | —   | —   | —   | —   | —   | —   | P   | —   | —   | E   |
| **LUMEN**            | E   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   | —   |

---

## 9. Checklist de conformidade por nova integração

Antes de merge de qualquer integração cross-BC:

- [ ] Origem publica **evento** ou expõe **port** — nunca entidade
- [ ] Destino implementa **ACL** se recebe evento ou query externa
- [ ] Payload contém apenas **IDs + dados mínimos** (ADR-0013)
- [ ] Handler **idempotente** registado
- [ ] **Ownership** documentado na matriz §4
- [ ] Evento registado em [DOMAIN_MODEL.md](DOMAIN_MODEL.md) §20
- [ ] Contrato import-linter actualizado se novo par de módulos
- [ ] Testes: publisher emite evento; consumer ACL traduz sem import cross-domain

---

## 10. Roadmap de activação das integrações

| Release          | Integrações activadas                                    | Pré-requisito                  |
| ---------------- | -------------------------------------------------------- | ------------------------------ |
| **v1.0–v1.1** ✅ | INT-081, INT-082 (intra-PB)                              | —                              |
| **v1.2**         | INT-080 + INT-001–015 (bus + handlers PB↔KM↔WF)          | ADR-0029, expand import-linter |
| **v1.3**         | INT-046 (HA port), INT-044                               | Authentication                 |
| **v1.4**         | INT-001–003, INT-070–073, INT-020–022                    | AI Orchestration               |
| **v1.5**         | INT-011–012, INT-060–062                                 | Design Critic piloto           |
| **v2.0**         | INT-030–033, INT-008 reconcile, INT-009–010, INT-049–050 | Production gates               |

---

## 11. Referências

| Documento                                                          | Conteúdo                       |
| ------------------------------------------------------------------ | ------------------------------ |
| [DOMAIN_MODEL.md](DOMAIN_MODEL.md) §3, §20                         | Context map + catálogo eventos |
| [CAPABILITY_MAP.md](CAPABILITY_MAP.md)                             | Capabilities ↔ BCs             |
| [c4/03-components.md](c4/03-components.md)                         | Relações componente            |
| [c4/04-code-organization.md](c4/04-code-organization.md)           | Pacotes e proibições import    |
| [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) | Event-driven                   |
| [ADR-0018](../adr/0018-geometry-references-not-domain-geometry.md) | Geometry refs                  |

---

## Histórico do Documento

| Versão | Data       | Alterações                                                        |
| ------ | ---------- | ----------------------------------------------------------------- |
| 1.0    | 2026-07-23 | Matriz completa + validação + diagramas — Enterprise Architecture |
| 1.1    | 2026-07-23 | Matriz master §4.0 com colunas exactas; revalidação código        |
