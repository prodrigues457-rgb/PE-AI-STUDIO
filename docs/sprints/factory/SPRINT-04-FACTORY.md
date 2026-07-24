# Sprint 4 — Development Factory

## Metadados

| Campo        | Valor                    |
| ------------ | ------------------------ |
| Sprint ID    | MEP-S4                   |
| MIP Sprint   | 4                        |
| Exec Sprint  | EXEC-S2                  |
| Release alvo | **v1.2.0 Pulse**         |
| Duração      | 2 semanas                |
| Gate         | **G1 Messaging live**    |
| Tests target | ≥180                     |
| Owner        | Backend Lead + Architect |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Activar **InProcessEventBus**; wire 8 use cases save→outbox→dispatch; ACL handlers KM + Studio Brain; **ProcessedEventStore**; tag **v1.2.0**.

## Arquitetura afetada

| Camada         | Mudança                                                |
| -------------- | ------------------------------------------------------ |
| Infrastructure | InProcessEventBus, outbox dispatcher, handler registry |
| Application    | EventDispatchService replaces discard                  |
| ACL            | KM + Studio handlers (stubs→live)                      |
| Config         | `PE_EVENT_BUS_ADAPTER=in_process`                      |

## Épicos

| ID   | Épico                           | Owner               |
| ---- | ------------------------------- | ------------------- |
| E4.1 | In-process event bus            | Backend Lead        |
| E4.2 | Use case dispatch integration   | Backend             |
| E4.3 | ACL cross-BC handlers           | Backend + Architect |
| E4.4 | ProcessedEventStore idempotency | Backend             |
| E4.5 | Release v1.2.0                  | Eng Lead            |

## Features

| ID   | Feature                             |
| ---- | ----------------------------------- |
| F4.1 | InProcessEventBus adapter           |
| F4.2 | Outbox dispatcher sync              |
| F4.3 | Wire 8 use cases to publisher       |
| F4.4 | DocumentRegisteredHandler (KM)      |
| F4.5 | ProjectBrainCreatedHandler (Studio) |
| F4.6 | ProcessedEventStore                 |
| F4.7 | Tag v1.2.0 + validation report      |

## User Stories

| ID    | Story                                      | SP  |
| ----- | ------------------------------------------ | --- |
| US4.1 | KM recebe DocumentRegistered via ACL.      | 8   |
| US4.2 | Eventos sobrevivem restart (outbox first). | 5   |
| US4.3 | Handler idempotente.                       | 5   |
| US4.4 | QA: UC → outbox → subscriber test.         | 8   |

## Tasks

| ID        | Task                                | P   |
| --------- | ----------------------------------- | --- |
| T4.1      | InProcessEventBus + registry        | P0  |
| T4.2      | Outbox dispatcher                   | P0  |
| T4.3      | Refactor 8 use cases                | P0  |
| T4.4      | KM ACL handler                      | P0  |
| T4.5      | Studio ACL handler                  | P0  |
| T4.6      | ProcessedEventStore                 | P0  |
| T4.7–T4.9 | Integration tests (2 handler paths) | P0  |
| T4.10     | Tag v1.2.0                          | P0  |

## Dependências

| Upstream        | Status      |
| --------------- | ----------- |
| Sprint 3 outbox | ✅ Required |
| ADR-0029        | ✅ Required |

## Arquivos envolvidos

```
src/atlas/project_brain/infrastructure/events/in_process_event_bus.py
src/atlas/project_brain/infrastructure/events/outbox_dispatcher.py
src/atlas/project_brain/application/services/event_dispatch_service.py
src/atlas/knowledge_model/infrastructure/acl/document_registered_handler.py
src/platform/studio_brain/infrastructure/acl/project_brain_created_handler.py
src/atlas/project_brain/application/use_cases/*.py
tests/integration/.../test_event_bus_*.py
```

## Componentes

| Componente           | Camada                | Ação   |
| -------------------- | --------------------- | ------ |
| InProcessEventBus    | infrastructure/events | Create |
| OutboxDispatcher     | infrastructure/events | Create |
| EventDispatchService | application/services  | Create |
| ProcessedEventStore  | infrastructure/events | Create |
| ACL Handlers         | infrastructure/acl    | Create |

## DDD envolvidos

- **Aggregates:** ProjectBrain emits events on all write UCs
- **ACL:** Handlers translate events → commands; no foreign entity imports
- **Idempotency:** ProcessedEventStore by event_id

## Eventos

| Evento              | Handler          |
| ------------------- | ---------------- |
| ProjectBrainCreated | StudioBrain ACL  |
| DocumentRegistered  | KM ACL           |
| All write events    | → outbox → bus   |
| **Target**          | Event Health ≥70 |

## Testes

| Tipo        | Mínimo                       |
| ----------- | ---------------------------- |
| Unit        | Bus, dispatcher, idempotency |
| Integration | 2 cross-BC paths             |
| Regression  | 175+ pass                    |

## Code Review

- **Architecture Reviewer** mandatory
- Verify ACL no domain entity imports
- Verify outbox same transaction as save

## Observabilidade

- Log event dispatch at INFO (event_type, aggregate_id)
- Log handler failures at ERROR with stack
- No metrics required

## Rollback

| Cenário        | Acção                                    |
| -------------- | ---------------------------------------- |
| Bus regression | Feature flag `PE_EVENT_BUS_ADAPTER=null` |
| v1.2.0 bad tag | Forward fix v1.2.1                       |
| Handler storm  | Disable handler registration             |

## Definition of Ready

- [ ] Sprint 3 DoD complete
- [ ] Outbox migration in all envs
- [ ] Handler contracts reviewed

## Definition of Done

- [ ] Tag **v1.2.0**
- [ ] 100% write UCs emit to outbox
- [ ] Event Health ≥70
- [ ] SPRINT_4_VALIDATION approved

## Definition of Tested

- [ ] Integration: CreateProjectBrain → handler invoked
- [ ] Idempotency: duplicate event ignored
- [ ] import-linter handlers pass
- [ ] ≥180 tests

## Definition of Released

- [ ] `release/v1.2.0` merged to main
- [ ] Annotated tag `v1.2.0`
- [ ] Release notes + CHANGELOG
- [ ] IMPLEMENTATION_VERSION → v1.2
- [ ] Back-merge to develop

## Critérios para fechar a Sprint

1. Gate G1 passed (Event Health ≥70)
2. Tag on main
3. Milestone M2 complete
4. Security prep for Sprint 5 kicked off
