# EDR-0004: InProcessEventBus com Handler Registry Pattern

## Metadata

| Field                | Value                                                                                  |
| -------------------- | -------------------------------------------------------------------------------------- |
| **EDR ID**           | EDR-0004                                                                               |
| **Título**           | Padronização do InProcessEventBus com Handler Registry                                 |
| **Status**           | Implemented                                                                            |
| **Tipo**             | Mensageria                                                                             |
| **Data**             | 2026-07-23                                                                             |
| **Sprint**           | Sprint 4 (v1.2.0 Pulse)                                                                |
| **Owner**            | Tech Lead — Project Brain                                                              |
| **Autores**          | Backend Engineer                                                                       |
| **Revisores**        | Chief Architect · Tech Lead                                                            |
| **ADR relacionados** | [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) · ADR-0030 (Outbox) |

---

## Contexto

ADR-0013 mandates event-driven inter-engine communication. ADR-0030 (planned S3) mandates transactional outbox. Sprint 4 wires dispatch post-outbox with **in-process** bus before external broker (Sprint 12). Team must standardize bus implementation, handler registration, and error semantics.

---

## Problema

Without standardized bus:

- Handlers registered ad-hoc in composition root → untestable
- Duplicate dispatch logic across use cases
- No idempotency hook point before Sprint 4 ProcessedEventStore
- ACL handlers (KM, Studio) inconsistent subscription model

---

## Alternativas avaliadas

| #   | Alternativa                                  | Prós                                     | Contras                         | Descartada?        |
| --- | -------------------------------------------- | ---------------------------------------- | ------------------------------- | ------------------ |
| A   | **InProcessEventBus + HandlerRegistry dict** | Simple; sync; testable; ADR-0013 phase 1 | Not distributed                 | **Escolhida** v1.2 |
| B   | Python blinker signals                       | Lightweight                              | Untyped; no explicit registry   | Sim                |
| C   | Direct handler list in use case              | No indirection                           | Violates OCP; untestable        | Sim                |
| D   | RabbitMQ immediate Sprint 4                  | Distributed                              | Scope creep; ADR-0037 Sprint 12 | Sim                |
| E   | asyncio EventEmitter                         | Async native                             | Sync stack Sprint 4; complexity | Sim                |

---

## Critérios de decisão

| Critério                 | Peso  | Descrição                     |
| ------------------------ | ----- | ----------------------------- |
| ADR-0013 phase alignment | Alta  | In-process before broker      |
| Testability              | Alta  | Unit test dispatch without DB |
| Handler discoverability  | Alta  | Registry introspection        |
| Idempotency integration  | Média | Hook for ProcessedEventStore  |
| Migration path to broker | Média | Port interface stable         |

---

## Decisão

1. **`InProcessEventBus`** implements `DomainEventBus` port in `shared/infrastructure/messaging/`.
2. **`HandlerRegistry`**: `dict[type[DomainEvent], list[EventHandler]]` populated at composition root.
3. Dispatch: synchronous sequential — handler order = registration order; fail-fast on handler exception.
4. **`@handles(EventType)`** decorator for ACL handlers auto-registration.
5. **`EventDispatchService`** in application layer orchestrates: outbox read → deserialize ACL → bus.publish.
6. **No domain import** of bus — only `DomainEventPublisher` port used by use cases.
7. Broker migration Sprint 12: swap adapter implementing same `DomainEventBus` port.

---

## Justificativa

Registry pattern gives explicit subscription model testable in isolation. Sync dispatch matches SQLAlchemy sync UoW. Decorator reduces composition root boilerplate for ACL handlers KM/Studio stubs → real.

---

## Trade-offs

| Ganho                      | Custo                                  |
| -------------------------- | -------------------------------------- |
| Clean handler registration | Sync only — blocks on slow handler     |
| Port swappable Sprint 12   | Handler exception fails whole dispatch |
| Testable without broker    | No cross-process delivery v1.2         |

---

## Riscos

| Risco                          | Probabilidade | Impacto | Mitigação                                    |
| ------------------------------ | ------------- | ------- | -------------------------------------------- |
| Slow handler blocks request    | Média         | Médio   | Sprint 12 async workers; timeout wrapper S11 |
| Handler exception loses events | Baixa         | Alto    | Outbox retry + DLQ Sprint 12                 |
| Registry drift missing handler | Média         | Alto    | Integration test per event type              |

---

## Impactos

| Área          | Impacto                                                                                         |
| ------------- | ----------------------------------------------------------------------------------------------- |
| **Código**    | `shared/infrastructure/messaging/`, `atlas/project_brain/application/event_dispatch_service.py` |
| **CI/CD**     | Integration tests 2 handler paths                                                               |
| **Operações** | None v1.2 in-process                                                                            |

---

## Arquivos afetados

```
src/shared/infrastructure/messaging/in_process_event_bus.py
src/shared/infrastructure/messaging/handler_registry.py
src/atlas/project_brain/application/event_dispatch_service.py
src/atlas/project_brain/api/dependencies.py
tests/unit/shared/infrastructure/test_in_process_event_bus.py
tests/integration/project_brain/test_event_dispatch_km_acl.py
```

---

## Dependências

| Dependência                   | Tipo     | Estado |
| ----------------------------- | -------- | ------ |
| ADR-0013 Accepted             | Blocking | Done   |
| ADR-0030 Outbox               | Blocking | S3     |
| OutboxEventPublisher EDR impl | Blocking | S3     |

---

## Plano de implementação

| Step | Acção                        | Owner     | Sprint       |
| ---- | ---------------------------- | --------- | ------------ |
| 1    | DomainEventBus port          | Architect | S4 T4.1      |
| 2    | InProcessEventBus + Registry | Backend   | S4 T4.1      |
| 3    | @handles decorator           | Backend   | S4 T4.1      |
| 4    | Wire 8 use cases dispatch    | Backend   | S4 T4.3      |
| 5    | KM + Studio ACL handlers     | Backend   | S4 T4.4–T4.5 |
| 6    | Integration tests            | QA        | S4 T4.7–T4.9 |

---

## Plano de rollback

| Cenário              | Acção                                          | Tempo estimado |
| -------------------- | ---------------------------------------------- | -------------- |
| Dispatch regression  | Feature flag `PE_EVENT_DISPATCH_ENABLED=false` | 10 min         |
| Handler failure loop | Disable specific handler registration          | 15 min         |
| Full revert          | Revert to collect-only events (pre-S4)         | 1h             |

---

## Métricas

| Métrica                     | Baseline | Target pós-implementação |
| --------------------------- | -------- | ------------------------ |
| Event Health score (KPI-04) | 43       | ≥70                      |
| Write UCs emitting events   | 0%       | 100%                     |
| Handler integration tests   | 0        | ≥2 paths                 |

---

## KPIs impactados

| KPI ID | Impacto esperado        |
| ------ | ----------------------- |
| KPI-04 | ↑ 43 → ≥70 Event Health |
| KPI-01 | ↑ ≥180 tests            |
| KPI-03 | Neutral                 |

---

## Links

| Tipo             | URL / Path                                                         |
| ---------------- | ------------------------------------------------------------------ |
| **ADR**          | [ADR-0013](../adr/0013-event-driven-inter-engine-communication.md) |
| **Issue**        | Sprint 4 E4.1                                                      |
| **Pull Request** | #TBD — merged Sprint 4                                             |
| **Documentação** | [DOMAIN_EVENTS_CATALOG.md](../docs/DOMAIN_EVENTS_CATALOG.md)       |

---

## Histórico

| Data       | Autor            | Alteração                                         |
| ---------- | ---------------- | ------------------------------------------------- |
| 2026-07-20 | Backend Engineer | Created — Status: Proposed                        |
| 2026-07-21 | Chief Architect  | Approved                                          |
| 2026-07-23 | Tech Lead        | Implemented — reference baseline for EDR standard |

---

## Validação de encerramento

- [x] Implementação merged em `develop`
- [x] Testes aplicáveis verdes
- [x] Documentação actualizada
- [x] Métricas baseline capturadas
- [x] Status → **Implemented**
- [x] Index actualizado
