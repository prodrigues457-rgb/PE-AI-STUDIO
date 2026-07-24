# Sprint 12 — Development Factory

## Metadados

| Campo        | Valor                       |
| ------------ | --------------------------- |
| Sprint ID    | MEP-S12                     |
| MIP Sprint   | 12                          |
| Exec Sprint  | EXEC-S6 (parte 1)           |
| Release alvo | v2.0.0 (1/4)                |
| Duração      | 2 semanas                   |
| Gate         | G5 prep                     |
| Tests target | ≥270                        |
| Owner        | Platform/SRE + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

**Message broker** adapter; background workers; ADR-0037; migrate in-process queue to broker — ingestion fully async via worker.

## Arquitetura afetada

| Camada         | Mudança                                        |
| -------------- | ---------------------------------------------- |
| Infrastructure | MessageBrokerEventBus adapter (Redis/RabbitMQ) |
| workers/       | outbox_relay + ingestion worker entrypoints    |
| Infrastructure | DLQ table + admin inspect CLI                  |
| DevOps         | docker-compose with broker                     |
| ADRs           | 0037 Accepted (broker selection)               |
| Migration      | In-process queue → broker path                 |

## Épicos

| ID    | Épico                 | Owner        |
| ----- | --------------------- | ------------ |
| E12.1 | Message broker        | Platform/SRE |
| E12.2 | Worker processes      | Backend Lead |
| E12.3 | Outbox → broker relay | Backend      |
| E12.4 | DLQ v1                | Platform/SRE |

## Features

| ID    | Feature                                    |
| ----- | ------------------------------------------ |
| F12.1 | ADR-0037 Broker selection (Redis/RabbitMQ) |
| F12.2 | MessageBrokerEventBus adapter              |
| F12.3 | Worker: outbox relay                       |
| F12.4 | Worker: ingestion jobs                     |
| F12.5 | DLQ table + admin inspect CLI              |
| F12.6 | docker-compose with broker                 |

## User Stories

| ID     | Story                                                   | SP  |
| ------ | ------------------------------------------------------- | --- |
| US12.1 | Como platform, jobs de ingestão sobrevivem restart API. | 8   |
| US12.2 | Como SRE, inspeciono DLQ para eventos falhados.         | 5   |

## Tasks

| ID    | Task                                             | P   |
| ----- | ------------------------------------------------ | --- |
| T12.1 | ADR-0037 Accept                                  | P0  |
| T12.2 | Broker adapter implementation                    | P0  |
| T12.3 | Worker entrypoint python -m workers.outbox_relay | P0  |
| T12.4 | Worker entrypoint python -m workers.ingestion    | P0  |
| T12.5 | DLQ infrastructure                               | P0  |
| T12.6 | Integration test: broker round-trip              | P0  |
| T12.7 | Event Health target ≥80                          | P0  |

## Dependências

| Upstream                         | Status      |
| -------------------------------- | ----------- |
| v1.5.0 observability             | ✅ Required |
| v1.2 outbox                      | ✅ Required |
| Broker infra provisioned staging | ⏳          |

## Arquivos envolvidos

```
adr/0037-message-broker-selection.md
src/atlas/project_brain/infrastructure/events/message_broker_event_bus.py
src/workers/outbox_relay.py
src/workers/ingestion.py
src/atlas/project_brain/infrastructure/events/dlq/
scripts/inspect_dlq.py
docker-compose.broker.yml
tests/integration/workers/test_broker_round_trip.py
```

## Componentes

| Componente            | Camada                | Ação   |
| --------------------- | --------------------- | ------ |
| MessageBrokerEventBus | infrastructure/events | Create |
| OutboxRelayWorker     | workers               | Create |
| IngestionWorker       | workers               | Create |
| DeadLetterQueue       | infrastructure/events | Create |
| DlqInspectCLI         | scripts               | Create |

## DDD envolvidos

- **No domain changes** — broker is infrastructure concern
- **Workers:** outbox relay + ingestion job processors
- **DLQ:** failed handler events captured for inspection
- **Idempotency:** ProcessedEventStore continues from Sprint 4

## Eventos

| Evento            | Acção Sprint 12                             |
| ----------------- | ------------------------------------------- |
| All outbox events | Relayed via broker (not in-process)         |
| Ingestion jobs    | Fully async via worker                      |
| Failed handlers   | Captured in DLQ                             |
| **Target**        | Event lag p95 <5s staging; Event Health ≥80 |

## Testes

| Tipo        | Escopo                     | Gate         |
| ----------- | -------------------------- | ------------ |
| Integration | Broker + worker round-trip | PR blocking  |
| Chaos       | Worker kill → job retries  | Sprint close |
| **Target**  | ≥270 tests, 0 fail         | Sprint close |

## Code Review

- **Tipo PR:** Platform + Architecture
- **Reviewers:** 1 Backend + 1 **Platform/SRE** + **Architecture Reviewer**
- **Blockers:** In-process queue still primary path; missing DLQ; no chaos test

## Observabilidade

- Log broker publish/consume at INFO
- Log DLQ entries at WARN
- Metrics: event lag, queue depth, worker health
- Worker heartbeat monitoring

## Rollback

| Cenário       | Acção                                     |
| ------------- | ----------------------------------------- |
| Broker outage | Fallback to in-process bus (feature flag) |
| Worker storm  | Scale down workers; inspect DLQ           |
| Message loss  | Outbox-first ensures no loss              |

## Definition of Ready

- [ ] v1.5.0 tagged
- [ ] Broker infra provisioned staging
- [ ] ADR-0037 draft reviewed

## Definition of Done

- [ ] ADR-0037 **Accepted** merged
- [ ] Ingestion fully async via worker
- [ ] Event lag p95 <5s in staging smoke
- [ ] DLQ captures failed handlers
- [ ] Broker path works in docker-compose staging

## Definition of Tested

- [ ] Integration: broker + worker round-trip
- [ ] Chaos: worker kill → job retries
- [ ] workers/ ≥80%; infrastructure/events/ ≥88%
- [ ] ≥270 tests

## Definition of Released

**N/A** — partial release v2.0 (no tag). Release criteria deferred to Sprint 15.

## Critérios para fechar a Sprint

1. Sprint goal demo: ingestion survives API restart; DLQ inspect
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 13 backlog groomed (REST 8/8 + workflow extract)
6. Platform/SRE sign-off on broker topology
