# Catálogo Oficial de Domain Events — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                     |
| ----------------------------- | ----------------------------------------- |
| **Versão**                    | 1.0                                       |
| **Status**                    | Ativo                                     |
| **Tipo**                      | Catálogo enterprise — domain events       |
| **Arquitetura de referência** | v1.0 (congelada)                          |
| **Owner**                     | Enterprise Architecture / Domain          |
| **Última revisão**            | 2026-07-23                                |
| **Audiência**                 | Arquitetos, engenharia, SRE, integradores |

**Referências:** [Domain Model](DOMAIN_MODEL.md) · [BC Integration Matrix](BC_INTEGRATION_MATRIX.md) · [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) · [Software Architecture Bible Ch. 18](Software_Architecture_Bible.md) · [ENGINES_CATALOG](ENGINES_CATALOG.md)

**Base type:** `shared.domain.events.DomainEvent` — campos comuns a todos os eventos:

```python
event_id: UUID          # identificador único da ocorrência
occurred_at: datetime   # UTC, default factory
event_type: str         # property → nome da classe (ex: "DecisionRecorded")
```

**Regras globais (ADR-0013):**

1. Nomenclatura **passado** — facto imutável (`DecisionRecorded`, não `RecordDecision`).
2. Payload **mínimo** — IDs + dados alterados; nunca snapshot de agregado.
3. Domínio define eventos; infraestrutura fornece bus; domínio **nunca** importa tecnologia de fila.
4. Handlers cross-BC **traduzem via ACL** — nunca instanciam entidades estrangeiras.

---

## 1. Políticas transversais

### 1.1 Versionamento

| Camada             | Campo            | Valor actual          | Notas                                            |
| ------------------ | ---------------- | --------------------- | ------------------------------------------------ |
| **Schema domínio** | —                | **v1**                | Payload fields em dataclasses Python             |
| **Envelope wire**  | `schema_version` | **1** (planeado v1.2) | `EventSerializationACL` no bus                   |
| **Event type**     | `event_type`     | Nome da classe        | Estável; breaking change → novo evento ou versão |

**Regra de evolução:**

| Alteração              | Acção                                             |
| ---------------------- | ------------------------------------------------- |
| Campo opcional novo    | Minor bump envelope; consumidores antigos ignoram |
| Campo obrigatório novo | Major bump + dual-publish período de transição    |
| Renomear evento        | Novo evento + depreciar antigo (§8)               |
| Semântica alterada     | **Novo** evento; nunca reutilizar nome            |

### 1.2 Garantias de entrega

| Fase                   | Modo                    | Garantia                                    |
| ---------------------- | ----------------------- | ------------------------------------------- |
| **v1.0–v1.1** (actual) | In-process collect only | Nenhuma entrega cross-BC (`EventCollector`) |
| **v1.2**               | In-process sync bus     | At-least-once in-memory                     |
| **v2.0**               | Fila persistente        | At-least-once + DLQ                         |

### 1.3 Idempotência

| Mecanismo             | Chave natural                                                                                  |
| --------------------- | ---------------------------------------------------------------------------------------------- |
| `ProcessedEventStore` | `(event_id)` — preferido                                                                       |
| Fallback              | `(event_type, aggregate_id, business_key)` ex: `(DocumentRegistered, project_id, document_id)` |
| Ref updates           | Idempotentes por design (set/add by ID)                                                        |

### 1.4 Ordenação

| Scope              | Regra                                                             |
| ------------------ | ----------------------------------------------------------------- |
| **Intra-agregado** | Ordem de emissão preservada na mesma transacção UC                |
| **Inter-BC**       | **Sem** ordering global; partition key = `project_id` recomendado |
| **Workflow**       | `WorkflowAdvanced` deve preceder consumers que dependem de stage  |

### 1.5 Retenção

| Categoria                | Retenção               | Storage                 |
| ------------------------ | ---------------------- | ----------------------- |
| **Audit / traceability** | 7 anos (config office) | Event store append-only |
| **Operacional (fila)**   | 7 dias in-flight       | Redis/RabbitMQ          |
| **DLQ**                  | 30 dias                | DLQ topic + alerta      |
| **Observability**        | 90 dias                | Metrics/logs            |

### 1.6 Replay

| Cenário              | Suportado      | Condição                                          |
| -------------------- | -------------- | ------------------------------------------------- |
| Rebuild read model   | Sim (v1.2+)    | Handlers idempotentes                             |
| Disaster recovery    | Sim (v2.0+)    | Event store backup                                |
| Debug dev            | Sim            | In-process replay from fixture                    |
| **Compensação saga** | Não automática | Eventos são factos; correções = **novos** eventos |

### 1.7 Dead Letter Queue

| Condição                                 | Acção                                |
| ---------------------------------------- | ------------------------------------ |
| Handler falha após N retries (default 5) | Move to DLQ                          |
| Poison message (deserialização)          | DLQ imediato + alerta P1             |
| Schema version unsupported               | DLQ + metric `event_schema_rejected` |
| Silenciar falha                          | **Proibido** (ADR-0013)              |

### 1.8 Classificação de visibilidade

| Classe         | Definição                                                      |
| -------------- | -------------------------------------------------------------- |
| **Externo**    | Publicado no bus; consumidores cross-BC                        |
| **Interno**    | Consumido apenas dentro do mesmo BC (ou não publicado no bus)  |
| **Integração** | Envelope infra (`IntegrationEventEnvelope`) — não domain event |
| **Futuro**     | Especificado; não implementado                                 |
| **Depreciado** | Mantido para compat; não emitir em código novo                 |

---

## 2. Índice por bounded context

| BC                   | Implementados | Planeados | Secção |
| -------------------- | ------------- | --------- | ------ |
| Project Brain        | 9             | 3         | §3     |
| Knowledge Model      | 0             | 3         | §4     |
| Intent Engine        | 0             | 2         | §5     |
| Design Language      | 0             | 1         | §6     |
| Reasoning & Planning | 0             | TBD       | §7     |
| Workflow             | 0             | 2         | §8     |
| Studio Brain         | 0             | 3         | §9     |
| Human Actors         | 0             | 1         | §10    |
| Knowledge Repository | 0             | 2         | §11    |
| Genome (×7)          | 0             | 1         | §12    |
| Design Critic        | 0             | 1         | §13    |
| ORION                | 0             | 1         | §14    |
| NEXUS                | 0             | 1*        | §15    |
| LUMEN                | 0             | 2         | §16    |
| Infraestrutura (bus) | 0             | 1         | §17    |

_\* `GeometryReferenceRegistered` — ownership a reconciliar (PB emite hoje; alvo NEXUS)._

---

## 3. Bounded Context: Project Brain

**Aggregate origin:** `ProjectBrain`  
**Pacote:** `src/atlas/project_brain/domain/events/`  
**Estado bus:** Eventos recolhidos ✅ · dispatch ⬜ v1.2

---

### EVT-PB-001 — `ProjectBrainCreated`

| Campo                 | Valor                                                                                                               |
| --------------------- | ------------------------------------------------------------------------------------------------------------------- |
| **Nome**              | `ProjectBrainCreated`                                                                                               |
| **Aggregate Origin**  | `ProjectBrain`                                                                                                      |
| **Payload**           | `project_id`, `project_name`, `client` (ClientReference), `created_by` (ActorId) + base (`event_id`, `occurred_at`) |
| **Versionamento**     | Schema v1                                                                                                           |
| **Publicador**        | Project Brain — `ProjectBrain.create()`                                                                             |
| **Consumidores**      | Studio Brain (`ProjectLinkedHandler`), Audit, Observability                                                         |
| **Garantias**         | At-least-once (v1.2+)                                                                                               |
| **Idempotência**      | Obrigatória — chave `(event_id)` ou `(project_id)` único                                                            |
| **Ordenação**         | Primeiro evento do agregado                                                                                         |
| **Retenção**          | Audit 7y                                                                                                            |
| **Replay**            | Sim — re-index studio projects                                                                                      |
| **Compensação**       | Não — usar `ProjectArchived` futuro                                                                                 |
| **Dead Letter Queue** | Sim após 5 retries                                                                                                  |
| **Classificação**     | **Externo**                                                                                                         |
| **Estado**            | ✅ Implementado                                                                                                     |

**Exemplo:**

```json
{
    "event_type": "ProjectBrainCreated",
    "event_id": "550e8400-e29b-41d4-a716-446655440000",
    "occurred_at": "2026-07-23T14:00:00Z",
    "schema_version": 1,
    "project_id": "proj_abc123",
    "project_name": "Pavilhão Exposição 2027",
    "client": { "name": "Cliente X", "external_reference": "CRM-99" },
    "created_by": "actor_lead_01"
}
```

---

### EVT-PB-002 — `DocumentRegistered`

| Campo                 | Valor                                                                                 |
| --------------------- | ------------------------------------------------------------------------------------- |
| **Nome**              | `DocumentRegistered`                                                                  |
| **Aggregate Origin**  | `ProjectBrain` / entidade `Document`                                                  |
| **Payload**           | `project_id`, `document_id`, `document_type`, `title`, `uploaded_by`, `registered_at` |
| **Versionamento**     | Schema v1                                                                             |
| **Publicador**        | Project Brain — `register_document()`                                                 |
| **Consumidores**      | Knowledge Model (`DocumentRegisteredHandler`), Workflow (gate Understanding)          |
| **Garantias**         | At-least-once                                                                         |
| **Idempotência**      | Obrigatória — `(project_id, document_id)`                                             |
| **Ordenação**         | Por `project_id`; independente entre documentos                                       |
| **Retenção**          | Audit 7y                                                                              |
| **Replay**            | Sim — re-trigger ingestão KM                                                          |
| **Compensação**       | Não — novo doc ou status update via `DocumentIngested`                                |
| **Dead Letter Queue** | Sim                                                                                   |
| **Classificação**     | **Externo**                                                                           |
| **Estado**            | ✅ Implementado                                                                       |

**Exemplo:**

```json
{
    "event_type": "DocumentRegistered",
    "project_id": "proj_abc123",
    "document_id": "doc_brief_01",
    "document_type": "BRIEFING",
    "title": "Briefing Cliente v2",
    "uploaded_by": "actor_arch_01",
    "registered_at": "2026-07-23T14:05:00Z"
}
```

---

### EVT-PB-003 — `DecisionRecorded`

| Campo                 | Valor                                                                                 |
| --------------------- | ------------------------------------------------------------------------------------- |
| **Nome**              | `DecisionRecorded`                                                                    |
| **Aggregate Origin**  | `ProjectBrain` / entidade `Decision`                                                  |
| **Payload**           | `project_id`, `decision_id`, `author_id`, `recorded_at`, `supersedes?`                |
| **Versionamento**     | Schema v1                                                                             |
| **Publicador**        | Project Brain — `record_decision()`                                                   |
| **Consumidores**      | Knowledge Repository (audit), Workflow (gates), Traceability, Genome (learning input) |
| **Garantias**         | At-least-once                                                                         |
| **Idempotência**      | Obrigatória — `(decision_id)` imutável                                                |
| **Ordenação**         | Append-only por projecto                                                              |
| **Retenção**          | **Permanente** (imutável ADR-0017)                                                    |
| **Replay**            | Sim — audit rebuild                                                                   |
| **Compensação**       | **Proibida** — nova `DecisionRecorded` com `supersedes`                               |
| **Dead Letter Queue** | Sim — P2 alert (audit path)                                                           |
| **Classificação**     | **Externo**                                                                           |
| **Estado**            | ✅ Implementado                                                                       |

---

### EVT-PB-004 — `ConstraintAdded`

| Campo                 | Valor                                                                               |
| --------------------- | ----------------------------------------------------------------------------------- |
| **Nome**              | `ConstraintAdded`                                                                   |
| **Aggregate Origin**  | `ProjectBrain` / entidade `Constraint`                                              |
| **Payload**           | `project_id`, `constraint_id`, `category`, `severity`, `recorded_by`, `recorded_at` |
| **Versionamento**     | Schema v1                                                                           |
| **Publicador**        | Project Brain — `add_constraint()`                                                  |
| **Consumidores**      | Design Critic, Reasoning & Planning, Workflow                                       |
| **Garantias**         | At-least-once                                                                       |
| **Idempotência**      | Obrigatória — `(constraint_id)`                                                     |
| **Ordenação**         | Por projecto                                                                        |
| **Retenção**          | Audit 7y                                                                            |
| **Replay**            | Sim                                                                                 |
| **Compensação**       | Append-only — nova constraint; não delete                                           |
| **Dead Letter Queue** | Sim                                                                                 |
| **Classificação**     | **Externo**                                                                         |
| **Estado**            | ✅ Implementado                                                                     |

---

### EVT-PB-005 — `TaskCreated`

| Campo                 | Valor                                                           |
| --------------------- | --------------------------------------------------------------- |
| **Nome**              | `TaskCreated`                                                   |
| **Aggregate Origin**  | `ProjectBrain` / entidade `Task`                                |
| **Payload**           | `project_id`, `task_id`, `assignee`, `workflow_stage`, `status` |
| **Versionamento**     | Schema v1                                                       |
| **Publicador**        | Project Brain — `create_task()`                                 |
| **Consumidores**      | Workflow (futuro), Notifications (futuro)                       |
| **Garantias**         | At-least-once                                                   |
| **Idempotência**      | Obrigatória — `(task_id)`                                       |
| **Ordenação**         | Por projecto                                                    |
| **Retenção**          | Operacional 1y                                                  |
| **Replay**            | Sim                                                             |
| **Compensação**       | `TaskStatusUpdated` (futuro interno) — não implementado         |
| **Dead Letter Queue** | Sim                                                             |
| **Classificação**     | **Interno** → **Externo** quando Workflow subscrever            |
| **Estado**            | ✅ Implementado · bus ⬜                                        |

---

### EVT-PB-006 — `MeetingRecorded`

| Campo                 | Valor                                             |
| --------------------- | ------------------------------------------------- |
| **Nome**              | `MeetingRecorded`                                 |
| **Aggregate Origin**  | `ProjectBrain` / entidade `Meeting`               |
| **Payload**           | `project_id`, `meeting_id`, `held_at`             |
| **Versionamento**     | Schema v1                                         |
| **Publicador**        | Project Brain — `record_meeting()`                |
| **Consumidores**      | Knowledge Model (futuro — extract actions), Audit |
| **Garantias**         | At-least-once                                     |
| **Idempotência**      | Obrigatória — `(meeting_id)`                      |
| **Ordenação**         | Append-only                                       |
| **Retenção**          | Audit 7y                                          |
| **Replay**            | Sim                                               |
| **Compensação**       | Não                                               |
| **Dead Letter Queue** | Sim                                               |
| **Classificação**     | **Interno** (v1) / **Externo** (v1.4 KM ingest)   |
| **Estado**            | ✅ Implementado                                   |

---

### EVT-PB-007 — `WorkflowAdvanced`

| Campo                 | Valor                                                           |
| --------------------- | --------------------------------------------------------------- |
| **Nome**              | `WorkflowAdvanced`                                              |
| **Aggregate Origin**  | `ProjectBrain` (`WorkflowState`)                                |
| **Payload**           | `project_id`, `from_stage`, `to_stage`                          |
| **Versionamento**     | Schema v1                                                       |
| **Publicador**        | Project Brain — `advance_workflow_stage()`                      |
| **Consumidores**      | Workflow BC, ORION, NEXUS, LUMEN, Design Critic, Observability  |
| **Garantias**         | At-least-once                                                   |
| **Idempotência**      | Recomendada — `(project_id, from_stage, to_stage, occurred_at)` |
| **Ordenação**         | **Strict** por `project_id` — sequential stages                 |
| **Retenção**          | Audit 7y                                                        |
| **Replay**            | Sim — com cautela (re-evaluate gates)                           |
| **Compensação**       | Rollback via `DecisionRecorded` + manual stage (human)          |
| **Dead Letter Queue** | Sim — P1 if blocks pipeline                                     |
| **Classificação**     | **Externo**                                                     |
| **Estado**            | ✅ Implementado                                                 |

**Nota:** Substitui semanticamente `ProjectStageAdvanced` (depreciado — §8).

---

### EVT-PB-008 — `ProjectStageBlocked`

| Campo                 | Valor                                                   |
| --------------------- | ------------------------------------------------------- |
| **Nome**              | `ProjectStageBlocked`                                   |
| **Aggregate Origin**  | `ProjectBrain`                                          |
| **Payload**           | `project_id`, `from_stage`, `attempted_stage`, `reason` |
| **Versionamento**     | Schema v1                                               |
| **Publicador**        | Project Brain — gate rejection                          |
| **Consumidores**      | Observability, UI/API notifications, Workflow audit     |
| **Garantias**         | At-least-once                                           |
| **Idempotência**      | Recomendada — dedup por time window                     |
| **Ordenação**         | Por projecto                                            |
| **Retenção**          | Operacional 90d + audit sample                          |
| **Replay**            | Sim — analytics only                                    |
| **Compensação**       | N/A — informativo                                       |
| **Dead Letter Queue** | Sim (low priority)                                      |
| **Classificação**     | **Externo**                                             |
| **Estado**            | ✅ Implementado                                         |

---

### EVT-PB-009 — `GeometryReferenceRegistered`

| Campo                 | Valor                                                                                       |
| --------------------- | ------------------------------------------------------------------------------------------- |
| **Nome**              | `GeometryReferenceRegistered`                                                               |
| **Aggregate Origin**  | `ProjectBrain` _(actual)_ → **NEXUS** _(alvo ADR reconciliação)_                            |
| **Payload**           | `project_id`, `geometry_id`, `execution_engine`, `artifact_ref`, `created_by`, `created_at` |
| **Versionamento**     | Schema v1                                                                                   |
| **Publicador**        | Project Brain hoje — `register_geometry_reference()`                                        |
| **Consumidores**      | LUMEN, Design Critic (metadata), Workflow (Documentation gate)                              |
| **Garantias**         | At-least-once                                                                               |
| **Idempotência**      | Obrigatória — `(geometry_id)`                                                               |
| **Ordenação**         | Após `WorkflowAdvanced` → Geometry                                                          |
| **Retenção**          | Audit 7y                                                                                    |
| **Replay**            | Sim                                                                                         |
| **Compensação**       | `GeometryReferenceRevoked` (futuro)                                                         |
| **Dead Letter Queue** | Sim                                                                                         |
| **Classificação**     | **Externo**                                                                                 |
| **Estado**            | ✅ Implementado · ownership 🟡                                                              |

---

### EVT-PB-F01 — `DocumentIngested` _(futuro)_

| Campo                 | Valor                                                                        |
| --------------------- | ---------------------------------------------------------------------------- |
| **Nome**              | `DocumentIngested`                                                           |
| **Aggregate Origin**  | Knowledge Model _(publisher alvo)_ ou PB status update                       |
| **Payload**           | `project_id`, `document_id`, `ingestion_status`, `parsed_at?`, `confidence?` |
| **Versionamento**     | Schema v1 (draft)                                                            |
| **Publicador**        | Knowledge Model (alvo)                                                       |
| **Consumidores**      | Project Brain (update `Document.IngestionStatus`), Indexers                  |
| **Garantias**         | At-least-once                                                                |
| **Idempotência**      | Obrigatória                                                                  |
| **Ordenação**         | Após `DocumentRegistered`                                                    |
| **Retenção**          | Operacional 1y                                                               |
| **Replay**            | Sim                                                                          |
| **Compensação**       | Re-ingest command                                                            |
| **Dead Letter Queue** | Sim                                                                          |
| **Classificação**     | **Externo** · **Futuro** v1.4                                                |
| **Estado**            | ⬜ Planeado                                                                  |

---

### EVT-PB-F02 — `ProjectCompleted` _(futuro)_

| Campo                | Valor                                                  |
| -------------------- | ------------------------------------------------------ |
| **Nome**             | `ProjectCompleted`                                     |
| **Aggregate Origin** | `ProjectBrain` / Workflow                              |
| **Payload**          | `project_id`, `completed_at`, `completed_by` (ActorId) |
| **Publicador**       | Workflow / Project Brain                               |
| **Consumidores**     | Studio Brain, Knowledge Repository, Genome ×7          |
| **Garantias**        | Exactly-once semantics recommended                     |
| **Idempotência**     | Obrigatória — `(project_id)`                           |
| **Classificação**    | **Externo** · **Futuro** v1.2+                         |
| **Estado**           | ⬜ Planeado                                            |

---

### EVT-PB-F03 — `ProjectArchived` _(futuro)_

| Campo                | Valor                                      |
| -------------------- | ------------------------------------------ |
| **Nome**             | `ProjectArchived`                          |
| **Aggregate Origin** | `ProjectBrain`                             |
| **Payload**          | `project_id`, `archived_at`, `archived_by` |
| **Publicador**       | Project Brain                              |
| **Consumidores**     | Studio Brain, API read models              |
| **Classificação**    | **Externo** · **Futuro** v1.2              |
| **Estado**           | ⬜ Planeado                                |

---

## 4. Bounded Context: Knowledge Model

**Aggregate origin:** `KnowledgeScope` / `KnowledgeItem`  
**Pacote:** `src/atlas/knowledge_model/domain/events/` (scaffold)

### EVT-KM-001 — `KnowledgeItemAdded` _(futuro v1.4)_

| Campo             | Valor                                                                                             |
| ----------------- | ------------------------------------------------------------------------------------------------- |
| **Payload**       | `project_id`, `item_id`, `item_type`, `label`, `confidence`, `source_refs[]`                      |
| **Publicador**    | Knowledge Model                                                                                   |
| **Consumidores**  | Project Brain (ref), Vector/graph infra, Reasoning                                                |
| **Idempotência**  | Obrigatória — `(item_id)`                                                                         |
| **Ordenação**     | Por projecto; parallel items OK                                                                   |
| **Retenção**      | Audit 7y                                                                                          |
| **Replay**        | Sim — reindex                                                                                     |
| **DLQ**           | Sim                                                                                               |
| **Classificação** | **Externo** · **Futuro**                                                                          |
| **Exemplo**       | `{"item_id":"ki_001","item_type":"Requirement","confidence":0.87,"source_refs":["doc_brief_01"]}` |

### EVT-KM-002 — `KnowledgeRelationAdded` _(futuro)_

| Campo             | Valor                                                       |
| ----------------- | ----------------------------------------------------------- |
| **Payload**       | `project_id`, `from_item_id`, `to_item_id`, `relation_type` |
| **Publicador**    | Knowledge Model                                             |
| **Consumidores**  | Graph infra, Reasoning                                      |
| **Idempotência**  | Obrigatória — tuple `(from, to, type)`                      |
| **Classificação** | **Externo** · **Futuro**                                    |

### EVT-KM-003 — `KnowledgeItemConfirmed` _(futuro interno)_

| Campo             | Valor                                     |
| ----------------- | ----------------------------------------- |
| **Payload**       | `item_id`, `confirmed_by`, `confirmed_at` |
| **Publicador**    | Knowledge Model                           |
| **Consumidores**  | Interno KM + optional PB notification     |
| **Classificação** | **Interno** · **Futuro**                  |

---

## 5. Bounded Context: Intent Engine

**Aggregate origin:** `Intent` / `ArchitecturalGoal`

### EVT-IE-001 — `IntentDeclared` _(futuro v1.4)_

| Campo             | Valor                                                                                                           |
| ----------------- | --------------------------------------------------------------------------------------------------------------- |
| **Payload**       | `project_id`, `intent_id`, `stated_by` (ActorId), `declared_at`, `raw_objective` (truncated 500 chars max wire) |
| **Publicador**    | Intent Engine                                                                                                   |
| **Consumidores**  | Project Brain (`IntentCollectionRef`), Reasoning                                                                |
| **Idempotência**  | Obrigatória — `(intent_id)`                                                                                     |
| **Ordenação**     | Por projecto                                                                                                    |
| **Garantias**     | At-least-once                                                                                                   |
| **Compensação**   | Nova intent; nunca delete                                                                                       |
| **Classificação** | **Externo** · **Futuro**                                                                                        |

**Exemplo:**

```json
{
    "event_type": "IntentDeclared",
    "project_id": "proj_abc123",
    "intent_id": "intent_01",
    "stated_by": "actor_arch_01",
    "raw_objective": "Maximizar fluxo de visitantes no pavilhão"
}
```

### EVT-IE-002 — `ArchitecturalGoalDerived` _(futuro)_

| Campo             | Valor                                                                                 |
| ----------------- | ------------------------------------------------------------------------------------- |
| **Payload**       | `project_id`, `goal_id`, `intent_id`, `category`, `priority`, `requires_confirmation` |
| **Publicador**    | Intent Engine                                                                         |
| **Consumidores**  | Project Brain (ref), Reasoning, ORION (indirect)                                      |
| **Idempotência**  | Obrigatória — `(goal_id)`                                                             |
| **Classificação** | **Externo** · **Futuro**                                                              |

---

## 6. Bounded Context: Design Language

### EVT-DL-001 — `DesignLanguageApplied` _(futuro)_

| Campo             | Valor                                                  |
| ----------------- | ------------------------------------------------------ |
| **Payload**       | `project_id`, `profile_id`, `applied_at`, `applied_by` |
| **Publicador**    | Design Language                                        |
| **Consumidores**  | Project Brain, Intent Engine                           |
| **Idempotência**  | Obrigatória                                            |
| **Classificação** | **Externo** · **Futuro** v1.4+                         |

---

## 7. Bounded Context: Reasoning & Planning

### EVT-RP-FUTURE — _(TBD)_

| Evento candidato        | Propósito                       |
| ----------------------- | ------------------------------- |
| `PlanArtifactPublished` | Plano advisory publicado        |
| `SuggestionRecorded`    | Sugestão IA — **nunca** decisão |

**Classificação:** **Futuro** — ADR required before implementation.

---

## 8. Bounded Context: Workflow

### EVT-WF-001 — `ProjectStageAdvanced` _(depreciado)_

| Campo             | Valor                                                            |
| ----------------- | ---------------------------------------------------------------- |
| **Nome**          | `ProjectStageAdvanced`                                           |
| **Estado**        | **Depreciado** — usar `WorkflowAdvanced` (EVT-PB-007)            |
| **Motivo**        | Duplicidade Bible vs implementação; PB owns workflow state today |
| **Migração**      | Dual-subscribe v1.2 → remove v2.0                                |
| **Classificação** | **Depreciado**                                                   |

### EVT-WF-F01 — `ProjectCompleted` _(futuro — shared with PB)_

Ver EVT-PB-F02 — publisher ownership TBD (Workflow vs PB) via ADR Fase D1.

---

## 9. Bounded Context: Studio Brain

**Aggregate origin:** `StudioBrain`

### EVT-SB-F01 — `StudioBrainCreated` _(futuro)_

| Payload | `studio_id`, `office_name`, `created_at` |
| Consumidores | Admin, Audit |
| Classificação | **Externo** · **Futuro** v2.0 |

### EVT-SB-F02 — `ProjectLinkedToStudio` _(futuro)_

| Payload | `studio_id`, `project_id`, `linked_at` |
| Trigger | Handler of `ProjectBrainCreated` |
| Classificação | **Interno** SB / **Externo** se publicado |

### EVT-SB-F03 — `ProjectCompletedInStudio` _(futuro)_

| Payload | `studio_id`, `project_id`, `archived_at` |
| Trigger | `ProjectCompleted` |
| Consumidores | Genome learning pipeline |
| Classificação | **Externo** · **Futuro** |

---

## 10. Bounded Context: Human Actors

### EVT-HA-F01 — `HumanActorRegistered` _(futuro interno)_

| Campo             | Valor                                                               |
| ----------------- | ------------------------------------------------------------------- |
| **Payload**       | `actor_id`, `email`, `registered_at`                                |
| **Publicador**    | Human Actors                                                        |
| **Consumidores**  | Interno HA; Studio Brain roster sync                                |
| **Classificação** | **Interno** (default) · opcional externo v1.3 auth                  |
| **Nota**          | Authorship rejections **não** são domain events — são domain errors |

---

## 11. Bounded Context: Knowledge Repository

### EVT-KR-F01 — `LessonLearnedRecorded` _(futuro)_

| Payload | `entry_id`, `studio_id`, `source_project_id`, `recorded_by` |
| Trigger | Handler `ProjectCompleted` |
| Classificação | **Externo** · **Futuro** v2.0 |

### EVT-KR-F02 — `RepositoryEntryVersioned` _(futuro interno)_

| Payload | `entry_id`, `version`, `updated_at` |
| Classificação | **Interno** KR |

---

## 12. Bounded Context: Genome (×7 domínios)

**Aggregate origin:** `GenomePrinciple` (por domínio)

### EVT-GM-001 — `GenomePrincipleLearned` _(futuro)_

| Campo             | Valor                                                                       |
| ----------------- | --------------------------------------------------------------------------- |
| **Payload**       | `studio_id`, `domain` (spatial                                              | material | …), `principle_id`, `approved_by`, `learned_from_project_id?`, `confidence` |
| **Publicador**    | Genome domain BC                                                            |
| **Consumidores**  | Studio Brain, Project Brain (ref refresh)                                   |
| **Idempotência**  | Obrigatória — `(principle_id)`                                              |
| **Ordenação**     | Async batch pós-projecto                                                    |
| **Retenção**      | Permanente (office DNA)                                                     |
| **Replay**        | Sim                                                                         |
| **Compensação**   | `GenomePrincipleRetired` (futuro)                                           |
| **DLQ**           | Sim                                                                         |
| **Classificação** | **Externo** · **Futuro** v2.0                                               |
| **Exemplo**       | `{"domain":"spatial","principle_id":"gp_01","approved_by":"actor_lead_01"}` |

---

## 13. Bounded Context: Design Critic

**Aggregate origin:** `Critique`

### EVT-DC-001 — `CritiquePublished` _(futuro v1.5)_

| Campo                   | Valor                                                                                                     |
| ----------------------- | --------------------------------------------------------------------------------------------------------- |
| **Payload**             | `project_id`, `critique_id`, `target_ref`, `overall_score?`, `evaluator`, `published_at`, `finding_count` |
| **Publicador**          | Design Critic                                                                                             |
| **Consumidores**        | Project Brain (**ref/summary only** — ACL), UI                                                            |
| **Idempotência**        | Obrigatória — `(critique_id)`                                                                             |
| **Garantias**           | At-least-once                                                                                             |
| **Proibido no payload** | Full `EvaluationFinding[]` no evento cross-BC — query via DC API/port                                     |
| **Classificação**       | **Externo** · **Futuro**                                                                                  |
| **Exemplo**             | `{"critique_id":"crit_01","overall_score":72,"finding_count":8}`                                          |

---

## 14. Bounded Context: ORION

**Aggregate origin:** `OptimizationRun` / `ParametricDefinition`

### EVT-OR-001 — `ParametricExecutionCompleted` _(futuro v2.0)_

| Campo             | Valor                                                                    |
| ----------------- | ------------------------------------------------------------------------ |
| **Payload**       | `project_id`, `run_id`, `definition_id`, `output_refs[]`, `completed_at` |
| **Publicador**    | ORION                                                                    |
| **Consumidores**  | NEXUS                                                                    |
| **Idempotência**  | Obrigatória — `(run_id)`                                                 |
| **Ordenação**     | Após workflow Parametric Strategy gate                                   |
| **Classificação** | **Externo** · **Futuro**                                                 |

---

## 15. Bounded Context: NEXUS

### EVT-NX-001 — `GeometryReferenceRegistered` _(alvo ownership)_

| Campo             | Valor                                                   |
| ----------------- | ------------------------------------------------------- |
| **Estado**        | Mesmo schema EVT-PB-009; **publisher migra** PB → NEXUS |
| **Consumidores**  | Project Brain (handler ACL), LUMEN                      |
| **Classificação** | **Externo** · **Futuro** reconciliação D-03             |

### EVT-NX-F01 — `GeometryExecutionFailed` _(futuro interno)_

| Payload | `project_id`, `engine`, `error_code`, `failed_at` |
| Classificação | **Interno** NEXUS + observability export |

---

## 16. Bounded Context: LUMEN

**Aggregate origin:** `RenderJob` / `PresentationPackage`

### EVT-LM-001 — `VisualizationCompleted` _(futuro)_

| Payload | `project_id`, `render_job_id`, `geometry_id`, `output_ref`, `completed_at` |
| Consumidores | Project Brain (ref), Notifications |
| Classificação | **Externo** · **Futuro** v2.0 |

### EVT-LM-002 — `PresentationGenerated` _(futuro)_

| Payload | `project_id`, `package_id`, `artifact_refs[]`, `generated_at` |
| Consumidores | Delivery/API, Notifications |
| Classificação | **Externo** · **Futuro** v2.0 |

---

## 17. Infraestrutura — Event Bus (não domain)

### EVT-INF-001 — `IntegrationEventEnvelope` _(wire contract)_

| Campo             | Valor                                                                                                                                        |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nome**          | `IntegrationEventEnvelope`                                                                                                                   |
| **Tipo**          | **Integração** — não é domain event                                                                                                          |
| **Payload**       | `schema_version`, `event_type`, `event_id`, `occurred_at`, `publisher_bc`, `partition_key`, `payload_json`, `correlation_id`, `causation_id` |
| **Publicador**    | Event Bus / Outbox                                                                                                                           |
| **Consumidores**  | Todos handlers infra                                                                                                                         |
| **Garantias**     | At-least-once (v2.0)                                                                                                                         |
| **Idempotência**  | `event_id`                                                                                                                                   |
| **Ordenação**     | `partition_key` = `project_id`                                                                                                               |
| **Retenção**      | Conforme §1.5                                                                                                                                |
| **Replay**        | Sim — from event store                                                                                                                       |
| **DLQ**           | Sim                                                                                                                                          |
| **Classificação** | **Externo** (infra)                                                                                                                          |

---

## 18. Resumo — classificação global

### 18.1 Eventos externos (cross-BC bus)

| Evento                         | BC              | Estado           |
| ------------------------------ | --------------- | ---------------- |
| `ProjectBrainCreated`          | Project Brain   | ✅               |
| `DocumentRegistered`           | Project Brain   | ✅               |
| `DecisionRecorded`             | Project Brain   | ✅               |
| `ConstraintAdded`              | Project Brain   | ✅               |
| `WorkflowAdvanced`             | Project Brain   | ✅               |
| `ProjectStageBlocked`          | Project Brain   | ✅               |
| `GeometryReferenceRegistered`  | Project Brain*  | ✅               |
| `TaskCreated`                  | Project Brain   | ✅ (bus pending) |
| `MeetingRecorded`              | Project Brain   | ✅ (bus pending) |
| `DocumentIngested`             | Knowledge Model | ⬜               |
| `KnowledgeItemAdded`           | Knowledge Model | ⬜               |
| `KnowledgeRelationAdded`       | Knowledge Model | ⬜               |
| `IntentDeclared`               | Intent Engine   | ⬜               |
| `ArchitecturalGoalDerived`     | Intent Engine   | ⬜               |
| `DesignLanguageApplied`        | Design Language | ⬜               |
| `CritiquePublished`            | Design Critic   | ⬜               |
| `GenomePrincipleLearned`       | Genome          | ⬜               |
| `ProjectCompleted`             | Workflow/PB     | ⬜               |
| `ParametricExecutionCompleted` | ORION           | ⬜               |
| `VisualizationCompleted`       | LUMEN           | ⬜               |
| `PresentationGenerated`        | LUMEN           | ⬜               |

### 18.2 Eventos internos (intra-BC ou não publicados)

| Evento                     | BC                   | Notas                     |
| -------------------------- | -------------------- | ------------------------- |
| `KnowledgeItemConfirmed`   | Knowledge Model      | Human review loop         |
| `HumanActorRegistered`     | Human Actors         | Roster local              |
| `RepositoryEntryVersioned` | Knowledge Repository | Versioning                |
| `GeometryExecutionFailed`  | NEXUS                | Error path                |
| `TaskStatusUpdated`        | Project Brain        | Futuro — não emitido hoje |

### 18.3 Eventos futuros (roadmap)

| Release | Eventos novos                                                                |
| ------- | ---------------------------------------------------------------------------- |
| v1.2    | Bus wiring + `ProjectCompleted`, `ProjectArchived`                           |
| v1.4    | KM trio + `IntentDeclared` + `ArchitecturalGoalDerived` + `DocumentIngested` |
| v1.5    | `CritiquePublished`                                                          |
| v2.0    | ORION, LUMEN, Genome, Studio Brain events                                    |

### 18.4 Eventos depreciados

| Evento                 | Substituto         | Remoção alvo |
| ---------------------- | ------------------ | ------------ |
| `ProjectStageAdvanced` | `WorkflowAdvanced` | v2.0         |

---

## 19. Diagrama — fluxo de eventos por pipeline

```mermaid
sequenceDiagram
    participant PB as Project Brain
    participant KM as Knowledge Model
    participant IE as Intent Engine
    participant DC as Design Critic
    participant OR as ORION
    participant NX as NEXUS
    participant LM as LUMEN
    participant SB as Studio Brain

    PB->>KM: DocumentRegistered
    KM->>PB: KnowledgeItemAdded
    KM->>PB: DocumentIngested
    IE->>PB: IntentDeclared
    IE->>PB: ArchitecturalGoalDerived
    PB->>DC: ConstraintAdded
    DC->>PB: CritiquePublished
    PB->>PB: WorkflowAdvanced
    PB->>OR: WorkflowAdvanced (consume)
    OR->>NX: ParametricExecutionCompleted
    NX->>PB: GeometryReferenceRegistered
    NX->>LM: GeometryReferenceRegistered
    LM->>PB: VisualizationCompleted
    PB->>SB: ProjectCompleted
    SB->>SB: GenomePrincipleLearned
```

---

## 20. Diagrama — dependências publish/subscribe

```mermaid
flowchart LR
    subgraph publishers [Publicadores]
        PB[Project Brain]
        KM[Knowledge Model]
        IE[Intent Engine]
        DL[Design Language]
        DC[Design Critic]
        OR[ORION]
        NX[NEXUS]
        LM[LUMEN]
        GM[Genome]
        WF[Workflow]
    end

    subgraph bus [Event Bus v1.2+]
        B((Topic))
    end

    subgraph subscribers [Subscribers ACL]
        S1[PB Handlers]
        S2[KM Handlers]
        S3[SB Handlers]
        S4[DC Handlers]
        S5[Engine Adapters]
        S6[Observability]
    end

    PB & KM & IE & DL & DC & OR & NX & LM & GM & WF --> B
    B --> S1 & S2 & S3 & S4 & S5 & S6
```

---

## 21. Governança do catálogo

| Acção                | Requisito                                           |
| -------------------- | --------------------------------------------------- |
| Novo evento cross-BC | ADR + entrada neste catálogo + ACL handler          |
| Alteração payload    | Version bump + matriz compatibilidade               |
| Depreciar evento     | Secção §18.4 + dual-subscribe period                |
| Implementar evento   | Dataclass em `domain/events/` + teste emissão + doc |
| Remover evento       | Major version + nunca antes de v2.0 store migration |

**Registo alternativo:** [DOMAIN_MODEL.md](DOMAIN_MODEL.md) §20 (índice resumido).

---

## 22. Referências de implementação

| Evento                        | Ficheiro                                                         |
| ----------------------------- | ---------------------------------------------------------------- |
| `ProjectBrainCreated`         | `src/atlas/project_brain/domain/events/project_brain_created.py` |
| `DocumentRegistered`          | `document_registered.py`                                         |
| `DecisionRecorded`            | `decision_recorded.py`                                           |
| `ConstraintAdded`             | `constraint_added.py`                                            |
| `TaskCreated`                 | `task_created.py`                                                |
| `MeetingRecorded`             | `meeting_recorded.py`                                            |
| `WorkflowAdvanced`            | `workflow_advanced.py`                                           |
| `ProjectStageBlocked`         | `project_stage_blocked.py`                                       |
| `GeometryReferenceRegistered` | `geometry_reference_registered.py`                               |
| Base                          | `src/shared/domain/events/base.py`                               |

---

## Histórico do Documento

| Versão | Data       | Alterações                                                                             |
| ------ | ---------- | -------------------------------------------------------------------------------------- |
| 1.0    | 2026-07-23 | Catálogo oficial enterprise — 9 implementados + 25 planeados — Enterprise Architecture |
