# Sprint 8 — Development Factory

## Metadados

| Campo        | Valor                  |
| ------------ | ---------------------- |
| Sprint ID    | MEP-S8                 |
| MIP Sprint   | 8                      |
| Exec Sprint  | EXEC-S4 (parte 2)      |
| Release alvo | v1.4.0 (2/3)           |
| Duração      | 2 semanas              |
| Gate         | G3 prep                |
| Tests target | ≥220                   |
| Owner        | AI Lead + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Implementar **Knowledge Model BC** (4-layer); ACL handlers live; PgVector scaffold; ingestão **async queue stub** — E2E doc register → extract → event.

## Arquitetura afetada

| Camada                 | Mudança                                                                |
| ---------------------- | ---------------------------------------------------------------------- |
| atlas/knowledge_model/ | Full 4-layer BC per PRD-002                                            |
| Domain                 | KnowledgeScope VO, KnowledgeItem AR, KnowledgeItemAdded event          |
| Application            | AddKnowledgeItem, ExtractKnowledgeFromDocument UCs                     |
| Infrastructure         | PgVector extension, in-process job queue stub                          |
| ACL                    | DocumentRegisteredHandler → ingest; KnowledgeItemAddedHandler → PB ref |
| ADRs                   | 0034 Accepted (ingestion boundaries)                                   |

## Épicos

| ID   | Épico                            | Owner               |
| ---- | -------------------------------- | ------------------- |
| E8.1 | Knowledge Model 4-layer          | Backend Lead        |
| E8.2 | ACL handlers PB ↔ KM             | Backend + Architect |
| E8.3 | Document ingestion orchestration | AI Lead             |
| E8.4 | Vector store scaffold            | Backend             |

## Features

| ID   | Feature                                                 |
| ---- | ------------------------------------------------------- |
| F8.1 | ADR-0034 ingestion boundaries                           |
| F8.2 | KnowledgeScope VO + KnowledgeItem AR                    |
| F8.3 | AddKnowledgeItem, ExtractKnowledgeFromDocument UCs      |
| F8.4 | KnowledgeItemAdded event                                |
| F8.5 | Live DocumentRegisteredHandler → ingest command         |
| F8.6 | KnowledgeItemAddedHandler → PB KnowledgeScopeRef        |
| F8.7 | In-process job queue for extraction (not HTTP blocking) |
| F8.8 | PgVector extension migration                            |
| F8.9 | KnowledgeScopeRef VO on ProjectBrain                    |

## User Stories

| ID    | Story                                                                      | SP  |
| ----- | -------------------------------------------------------------------------- | --- |
| US8.1 | Como arquitecto, registo documento e ingestão corre em background.         | 8   |
| US8.2 | Como KM, extraio metadata/constraints com IA e publico KnowledgeItemAdded. | 8   |
| US8.3 | Como PB, actualizo referência ao scope sem importar entidades KM.          | 5   |

## Tasks

| ID   | Task                                                      | P   |
| ---- | --------------------------------------------------------- | --- |
| T8.1 | ADR-0034 Accept                                           | P0  |
| T8.2 | KM domain model per PRD-002                               | P0  |
| T8.3 | KM repositories + Alembic tables                          | P0  |
| T8.4 | Extraction orchestration UC → ai_gateway                  | P0  |
| T8.5 | Human review gate REQUIRES_REVIEW status                  | P0  |
| T8.6 | ACL handlers replace stubs from Sprint 4                  | P0  |
| T8.7 | PB migration: optional knowledge_scope_ref in snapshot    | P0  |
| T8.8 | Integration test: doc register → extract → event → PB ref | P0  |
| T8.9 | POST ingestion trigger endpoint (202 Accepted)            | P0  |

## Dependências

| Upstream            | Status      |
| ------------------- | ----------- |
| Sprint 7 AI Gateway | ✅ Required |
| Sprint 4 event bus  | ✅ Required |
| v1.3 auth           | ✅ Required |
| PRD-002 reviewed    | ⏳          |

## Arquivos envolvidos

```
adr/0034-ingestion-boundaries.md
src/atlas/knowledge_model/domain/
src/atlas/knowledge_model/application/
src/atlas/knowledge_model/infrastructure/
src/atlas/knowledge_model/infrastructure/acl/
src/atlas/project_brain/domain/value_objects/knowledge_scope_ref.py
alembic/versions/*_knowledge_model_*.py
alembic/versions/*_pgvector_*.py
tests/integration/atlas/knowledge_model/test_ingestion_e2e.py
```

## Componentes

| Componente                   | Camada                                   | Ação         |
| ---------------------------- | ---------------------------------------- | ------------ |
| KnowledgeItem                | atlas/knowledge_model/domain             | Create       |
| KnowledgeScope               | atlas/knowledge_model/domain             | Create       |
| ExtractKnowledgeFromDocument | atlas/knowledge_model/application        | Create       |
| DocumentRegisteredHandler    | atlas/knowledge_model/infrastructure/acl | Replace stub |
| KnowledgeItemAddedHandler    | atlas/project_brain/infrastructure/acl   | Create       |
| PgVectorStore                | atlas/knowledge_model/infrastructure     | Create       |
| InProcessJobQueue            | infrastructure/jobs                      | Create       |

## DDD envolvidos

- **Aggregate:** KnowledgeItem AR; KnowledgeScope VO
- **Aggregate:** ProjectBrain — KnowledgeScopeRef VO added
- **Events:** KnowledgeItemAdded (KM); DocumentRegistered (PB → ACL)
- **ACL:** Handlers translate events → commands; zero foreign entity imports
- **Invariantes:** Extraction async; human review gate REQUIRES_REVIEW; idempotent handlers

## Eventos

| Evento             | Handler / Acção                                                     |
| ------------------ | ------------------------------------------------------------------- |
| DocumentRegistered | KM ACL → ExtractKnowledgeFromDocument                               |
| KnowledgeItemAdded | PB ACL → update KnowledgeScopeRef                                   |
| **Target**         | E2E: RegisterDocument → async extract → KnowledgeItemAdded → PB ref |
| **Latency**        | <15s p95 OR 202 async (never block >60s)                            |

## Testes

| Tipo        | Escopo                         | Gate         |
| ----------- | ------------------------------ | ------------ |
| Unit        | KM domain, extraction UC       | PR blocking  |
| Integration | Full ingestion path (mock LLM) | PR blocking  |
| ACL         | Handler contract tests         | CI blocking  |
| **Target**  | ≥220 tests, 0 fail             | Sprint close |

## Code Review

- **Tipo PR:** Architecture + AI Feature
- **Reviewers:** 1 Backend + 1 **AI Lead** + **Architecture Reviewer** (mandatory)
- **Blockers:** Foreign entity imports in ACL; sync HTTP blocking >60s; missing human review gate

## Observabilidade

- Log ingestion job start/complete at INFO
- Log extraction failures at ERROR with correlation_id
- Log AI cost per extraction (token count)
- Metrics: ingestion queue depth (stub)

## Rollback

| Cenário                  | Acção                                   |
| ------------------------ | --------------------------------------- |
| AI cost overrun          | Daily cap stub enforced                 |
| Hallucinated constraints | Confidence + human review gate          |
| KM/PB sync failure       | Idempotent handlers; DLQ prep Sprint 12 |
| PgVector migration fail  | alembic downgrade; hotfix               |

## Definition of Ready

- [ ] Sprint 7 Gateway operational
- [ ] PRD-002 reviewed
- [ ] PgVector extension available in staging PG

## Definition of Done

- [ ] ADR-0034 **Accepted** merged
- [ ] KM BC pilot functional
- [ ] E2E: RegisterDocument → async extract → KnowledgeItemAdded → PB ref
- [ ] ACL: zero foreign entity imports
- [ ] Tests ≥220 total

## Definition of Tested

- [ ] Unit: KM domain, extraction UC
- [ ] Integration: full ingestion path (mock LLM)
- [ ] ACL: handler contract tests
- [ ] atlas/knowledge_model/ ≥85% domain, ≥80% infra
- [ ] ≥220 tests

## Definition of Released

**N/A** — partial release v1.4 (no tag). Release criteria deferred to Sprint 9.

## Critérios para fechar a Sprint

1. Sprint goal demo: doc register → async extract → PB ref update
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 9 backlog groomed (Intent Engine + REST 6/8)
6. Architect sign-off on KM BC boundaries
