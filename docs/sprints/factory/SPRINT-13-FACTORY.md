# Sprint 13 — Development Factory

## Metadados

| Campo        | Valor                    |
| ------------ | ------------------------ |
| Sprint ID    | MEP-S13                  |
| MIP Sprint   | 13                       |
| Exec Sprint  | EXEC-S6 (parte 2)        |
| Release alvo | v2.0.0 (2/4)             |
| Duração      | 2 semanas                |
| Gate         | G5 prep                  |
| Tests target | ≥280                     |
| Owner        | Backend Lead + Architect |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

**8/8 REST** use cases; extract WorkflowGatekeeper to `platform/workflow/`; ADR workflow ownership; GET `/api/v1/jobs/{id}` status.

## Arquitetura afetada

| Camada               | Mudança                                                 |
| -------------------- | ------------------------------------------------------- |
| platform/workflow/   | WorkflowGatekeeper domain service extracted (D-01)      |
| atlas/project_brain/ | PB delegates gate checks to WorkflowPort                |
| Presentation         | POST ScheduleMeeting, POST CompleteTask; GET /jobs/{id} |
| Application          | Job status store + endpoint                             |
| ADRs                 | Workflow extraction decision Accepted                   |
| OpenAPI              | Complete 8 use cases documented                         |

## Épicos

| ID    | Épico                      | Owner        |
| ----- | -------------------------- | ------------ |
| E13.1 | REST completeness          | Backend Lead |
| E13.2 | Workflow BC extract (D-01) | Architect    |
| E13.3 | Async job status API       | Backend      |

## Features

| ID    | Feature                                               |
| ----- | ----------------------------------------------------- |
| F13.1 | POST ScheduleMeeting, POST CompleteTask endpoints     |
| F13.2 | platform/workflow/ domain: WorkflowGatekeeper service |
| F13.3 | PB delegates gate checks to workflow port             |
| F13.4 | GET /api/v1/jobs/{id} status                          |
| F13.5 | ADR workflow extraction decision                      |
| F13.6 | OpenAPI complete 8 use cases                          |

## User Stories

| ID     | Story                                                | SP  |
| ------ | ---------------------------------------------------- | --- |
| US13.1 | Como arquitecto, completo workflow completo via API. | 8   |
| US13.2 | Como arquitecto, consulto status de job de ingestão. | 5   |

## Tasks

| ID    | Task                            | P   |
| ----- | ------------------------------- | --- |
| T13.1 | ADR: Workflow extraction Accept | P0  |
| T13.2 | Workflow domain service + port  | P0  |
| T13.3 | Refactor PB to use WorkflowPort | P0  |
| T13.4 | Remaining 2 REST routers        | P0  |
| T13.5 | Job status store + endpoint     | P0  |
| T13.6 | API integration test suite 8/8  | P0  |

## Dependências

| Upstream                         | Status      |
| -------------------------------- | ----------- |
| Sprint 12 workers                | ✅ Required |
| ADR-0016 workflow                | ✅ Accepted |
| Workflow extraction ADR reviewed | ⏳          |

## Arquivos envolvidos

```
adr/00XX-workflow-extraction.md
src/platform/workflow/domain/workflow_gatekeeper.py
src/platform/workflow/domain/ports/workflow_port.py
src/atlas/project_brain/api/routers/meetings.py
src/atlas/project_brain/api/routers/tasks.py
src/atlas/project_brain/api/routers/jobs.py
tests/integration/atlas/project_brain/test_rest_8_of_8.py
```

## Componentes

| Componente            | Camada                         | Ação   |
| --------------------- | ------------------------------ | ------ |
| WorkflowGatekeeper    | platform/workflow/domain       | Create |
| WorkflowPort          | platform/workflow/domain/ports | Create |
| ScheduleMeetingRouter | api/routers                    | Create |
| CompleteTaskRouter    | api/routers                    | Create |
| JobStatusStore        | infrastructure/jobs            | Create |
| JobsRouter            | api/routers                    | Create |

## DDD envolvidos

- **Service:** WorkflowGatekeeper extracted to platform/workflow/
- **Aggregate:** ProjectBrain delegates gate checks via WorkflowPort
- **Invariantes:** Domain PB: no inline gate logic (delegated)
- **Job status:** Async job tracking separate from domain events

## Eventos

| Evento           | Acção Sprint 13                  |
| ---------------- | -------------------------------- |
| MeetingScheduled | Emitted via ScheduleMeeting REST |
| TaskCompleted    | Emitted via CompleteTask REST    |
| Workflow gates   | Delegated to WorkflowGatekeeper  |
| **REST**         | 8/8 use cases complete           |

## Testes

| Tipo        | Escopo                    | Gate         |
| ----------- | ------------------------- | ------------ |
| Integration | 8 endpoint suite          | PR blocking  |
| Unit        | Workflow gatekeeper rules | PR blocking  |
| **Target**  | ≥280 tests, 0 fail        | Sprint close |

## Code Review

- **Tipo PR:** Architecture + Feature
- **Reviewers:** 1 Backend + **Architecture Reviewer** (mandatory)
- **Blockers:** Inline gate logic in PB domain; incomplete REST surface; missing workflow ADR

## Observabilidade

- Log workflow gate decisions at DEBUG
- Log job status queries at INFO
- Trace: REST → UC → WorkflowPort → response

## Rollback

| Cenário                        | Acção                           |
| ------------------------------ | ------------------------------- |
| Workflow extraction regression | Revert to inline gates (hotfix) |
| Job status inconsistency       | Reconcile from outbox events    |

## Definition of Ready

- [ ] Sprint 12 DoD complete
- [ ] Workflow extraction ADR reviewed
- [ ] OpenAPI schema for 6 endpoints stable

## Definition of Done

- [ ] 8/8 use cases exposed REST
- [ ] WorkflowGatekeeper callable from PB via port
- [ ] Domain PB: no inline gate logic (delegated)
- [ ] OpenAPI complete 8 use cases
- [ ] Tests ≥280

## Definition of Tested

- [ ] Integration: 8 endpoint suite
- [ ] Unit: workflow gatekeeper rules
- [ ] platform/workflow/ ≥85%; api/routers/ ≥90%
- [ ] ≥280 tests

## Definition of Released

**N/A** — partial release v2.0 (no tag). Release criteria deferred to Sprint 15.

## Critérios para fechar a Sprint

1. Sprint goal demo: full workflow via API; job status query
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 14 backlog groomed (bootstrap + CD)
6. Architect sign-off on workflow extraction
