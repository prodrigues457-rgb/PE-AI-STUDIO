# Enterprise Kanban — MEP Sprints 3–15

> [README](README.md) · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [MASTER_IMPLEMENTATION_PLAN](../../MASTER_IMPLEMENTATION_PLAN.md)

## Board Policy

| Column          | WIP Limit | Entry criteria                         | Exit criteria                   |
| --------------- | --------- | -------------------------------------- | ------------------------------- |
| **Backlog**     | ∞         | Story/task defined in factory pack     | DoR satisfied → Ready           |
| **Ready**       | 20        | DoR checklist complete; owner assigned | Dev picks card → In Progress    |
| **In Progress** | 8         | Branch created; prompt/task linked     | PR opened → Code Review         |
| **Code Review** | 10        | PR template + CI running               | Approved → Testing              |
| **Testing**     | 8         | Merge to develop or PR CI green        | DoT satisfied → Done            |
| **Done**        | ∞         | DoD + DoT for sprint scope             | Sprint close                    |
| **Blocked**     | —         | Impediment documented                  | Blocker resolved → prior column |

**Card types:** `Epic (E*)` · `Feature (F*)` · `Task (T*)` · `Release (tag)`

## Workflow

```mermaid
flowchart LR
    BL[Backlog] --> RD[Ready]
    RD --> IP[In Progress]
    IP --> CR[Code Review]
    CR --> TS[Testing]
    TS --> DN[Done]
    IP --> BK[Blocked]
    CR --> BK
    TS --> BK
    BK --> RD
```

## Factory Definitions (per sprint)

| Definition                         | When verified                              |
| ---------------------------------- | ------------------------------------------ |
| **DoR**                            | Card enters Ready                          |
| **DoD**                            | Card enters Done                           |
| **DoT** (Definition of Tested)     | Testing column exit                        |
| **DoRel** (Definition of Released) | Release tag sprints only (4, 6, 9, 11, 15) |

---

## Kanban Board (Sprints 3–15)

All epics and tasks grouped by sprint. Cards default to **Backlog** until sprint execution begins.

| Backlog                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Ready | In Progress | Code Review | Testing | Done | Blocked |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----- | ----------- | ----------- | ------- | ---- | ------- |
| **Sprint 3** · v1.2.0 (1/2) · Gate: G0 → G1 prep · Tests: ≥175<br><br>• **E3.1** ADR Reconciliation Pack<br>• **E3.2** DomainEventPublisher & dispatch context<br>• **E3.3** Outbox infrastructure<br>• **E3.4** UoW transaction boundary<br>• **E3.5** Event serialization ACL v1<br>• **E3.6** CI & engineering hardening<br>• **E3.7** Documentation sync<br>• **T3.1** Draft + Accept ADR-0029<br>• **T3.2** Draft + Accept ADR-0030<br>• **T3.3** DomainEventPublisher port<br>• **T3.4** Outbox model + repository<br>• **T3.5** Migration 002_outbox_events<br>• **T3.6** OutboxEventPublisher adapter<br>• **T3.7** SQLAlchemy UoW + session repos<br>• **T3.8** EventSerializationACL all 9 events<br>• **T3.9** CI postgres + pip-audit<br>• **T3.10** Docs + IMPLEMENTATION_VERSION bump |       |             |             |         |      |         |
| **Sprint 4** · **v1.2.0 Pulse** · Gate: **G1 Messaging live** · Tests: ≥180<br><br>• **E4.1** In-process event bus<br>• **E4.2** Use case dispatch integration<br>• **E4.3** ACL cross-BC handlers<br>• **E4.4** ProcessedEventStore idempotency<br>• **E4.5** Release v1.2.0<br>• **T4.1** InProcessEventBus + registry<br>• **T4.2** Outbox dispatcher<br>• **T4.3** Refactor 8 use cases<br>• **T4.4** KM ACL handler<br>• **T4.5** Studio ACL handler<br>• **T4.6** ProcessedEventStore<br>• **T4.7–T4.9** Integration tests (2 handler paths)<br>• **T4.10** Tag v1.2.0                                                                                                                                                                                                                        |       |             |             |         |      |         |
| **Sprint 5** · v1.3.0 (1/2) · Gate: G2 prep · Tests: ≥185<br><br>• **E5.1** Authentication ADRs<br>• **E5.2** JWT middleware<br>• **E5.3** OpenAPI security<br>• **E5.4** Dev token tooling<br>• **T5.1** ADR-0031 draft + Accept<br>• **T5.2** ADR-0032 draft + Accept<br>• **T5.3** presentation/auth/jwt_validator.py<br>• **T5.4** get_current_actor() Depends<br>• **T5.5** Protect /api/v1/project-brains/* routes<br>• **T5.6** OpenAPI HTTPBearer security scheme<br>• **T5.7** Auth tests: 401 missing, 401 expired, 200 valid<br>• **T5.8** Verify AuthorshipGuard unchanged; AI author rejected<br>• **T5.9** DEVELOPMENT.md auth section                                                                                                                                                |       |             |             |         |      |         |
| **Sprint 6** · **v1.3.0 Identity** · Gate: **G2 External pilot** · Tests: ≥190<br><br>• **E6.1** Actor injection<br>• **E6.2** REST expansion<br>• **E6.3** Human Actors scaffold<br>• **E6.4** Release v1.3.0<br>• **T6.1** Map JWT claims → ActorId<br>• **T6.2** Update CreateProjectBrainRequest — remove/limit created_by<br>• **T6.3** Implement routers: RegisterDocument, RecordDecision<br>• **T6.4** platform/human_actors/domain/entities/human_actor.py<br>• **T6.5** Auth E2E tests for new endpoints<br>• **T6.6** API breaking change notice in CHANGELOG<br>• **T6.7** Security re-audit: target ≥60<br>• **T6.8** Sprint validation + tag v1.3.0                                                                                                                                   |       |             |             |         |      |         |
| **Sprint 7** · v1.4.0 (1/3) · Gate: G3 prep · Tests: ≥200<br><br>• **E7.1** AI Gateway core<br>• **E7.2** Provider abstraction<br>• **E7.3** Prompt Manager v1<br>• **E7.4** Import-linter AI contracts<br>• **T7.1** ADR-0033 Accept<br>• **T7.2** ai_gateway/domain/ports/ — completion, embedding<br>• **T7.3** ai_gateway/infrastructure/providers/openai/<br>• **T7.4** ai_gateway/application/prompt_manager.py<br>• **T7.5** Unit tests with mocked HTTP<br>• **T7.6** Import-linter: verify no ai_gateway in atlas.domain<br>• **T7.7** Document env: OPENAI_API_KEY, rate limits                                                                                                                                                                                                           |       |             |             |         |      |         |
| **Sprint 8** · v1.4.0 (2/3) · Gate: G3 prep · Tests: ≥220<br><br>• **E8.1** Knowledge Model 4-layer<br>• **E8.2** ACL handlers PB ↔ KM<br>• **E8.3** Document ingestion orchestration<br>• **E8.4** Vector store scaffold<br>• **T8.1** ADR-0034 Accept<br>• **T8.2** KM domain model per PRD-002<br>• **T8.3** KM repositories + Alembic tables<br>• **T8.4** Extraction orchestration UC → ai_gateway<br>• **T8.5** Human review gate REQUIRES_REVIEW status<br>• **T8.6** ACL handlers replace stubs from Sprint 4<br>• **T8.7** PB migration: optional knowledge_scope_ref in snapshot<br>• **T8.8** Integration test: doc register → extract → event → PB ref<br>• **T8.9** POST ingestion trigger endpoint (202 Accepted)                                                                     |       |             |             |         |      |         |
| **Sprint 9** · **v1.4.0 Cognition** · Gate: **G3 AI E2E** · Tests: ≥240<br><br>• **E9.1** Intent Engine BC<br>• **E9.2** Context Builder v1<br>• **E9.3** REST 6/8<br>• **E9.4** Release v1.4.0<br>• **T9.1** IE domain per PRD-004<br>• **T9.2** Decomposer UC → ai_gateway<br>• **T9.3** Human confirm flow for goals<br>• **T9.4** Context Builder implementation<br>• **T9.5** Routers: AddConstraint, AdvanceWorkflow<br>• **T9.6** E2E intent flow test<br>• **T9.7** AI Readiness re-audit target ≥55<br>• **T9.8** Sprint validation + release v1.4.0                                                                                                                                                                                                                                       |       |             |             |         |      |         |
| **Sprint 10** · v1.5.0 (1/2) · Gate: G4 prep · Tests: ≥250<br><br>• **E10.1** OpenTelemetry integration<br>• **E10.2** Structured logging<br>• **E10.3** Health readiness<br>• **E10.4** Dockerfile v1<br>• **T10.1** ADRs 0035–0036 Accept<br>• **T10.2** OTel middleware + exporter config<br>• **T10.3** Span per use case (presentation/infrastructure)<br>• **T10.4** Readiness checks PostgreSQL<br>• **T10.5** Refactor: run_migrations_on_init=false prod default<br>• **T10.6** Dockerfile multi-stage<br>• **T10.7** Disable /docs when PE_ENV=production                                                                                                                                                                                                                                 |       |             |             |         |      |         |
| **Sprint 11** · **v1.5.0 Insight** · Gate: **G4 Observability** · Tests: ≥260<br><br>• **E11.1** AI telemetry<br>• **E11.2** Fallback router<br>• **E11.3** Event metrics<br>• **E11.4** Design Critic scaffold<br>• **E11.5** Release v1.5.0<br>• **T11.1** Instrument ai_gateway with OTel<br>• **T11.2** Fallback chain implementation<br>• **T11.3** Prometheus metrics endpoint (optional)<br>• **T11.4** DC domain: CritiquePublished event scaffold<br>• **T11.5** Load test baseline ATAM-LAT-001<br>• **T11.6** Performance re-audit target ≥45<br>• **T11.7** Sprint validation + release v1.5.0                                                                                                                                                                                          |       |             |             |         |      |         |
| **Sprint 12** · v2.0.0 (1/4) · Gate: G5 prep · Tests: ≥270<br><br>• **E12.1** Message broker<br>• **E12.2** Worker processes<br>• **E12.3** Outbox → broker relay<br>• **E12.4** DLQ v1<br>• **T12.1** ADR-0037 Accept<br>• **T12.2** Broker adapter implementation<br>• **T12.3** Worker entrypoint python -m workers.outbox_relay<br>• **T12.4** Worker entrypoint python -m workers.ingestion<br>• **T12.5** DLQ infrastructure<br>• **T12.6** Integration test: broker round-trip<br>• **T12.7** Event Health target ≥80                                                                                                                                                                                                                                                                        |       |             |             |         |      |         |
| **Sprint 13** · v2.0.0 (2/4) · Gate: G5 prep · Tests: ≥280<br><br>• **E13.1** REST completeness<br>• **E13.2** Workflow BC extract (D-01)<br>• **E13.3** Async job status API<br>• **T13.1** ADR: Workflow extraction Accept<br>• **T13.2** Workflow domain service + port<br>• **T13.3** Refactor PB to use WorkflowPort<br>• **T13.4** Remaining 2 REST routers<br>• **T13.5** Job status store + endpoint<br>• **T13.6** API integration test suite 8/8                                                                                                                                                                                                                                                                                                                                          |       |             |             |         |      |         |
| **Sprint 14** · v2.0.0 (3/4) · Gate: G5 prep · Tests: ≥290<br><br>• **E14.1** Bootstrap & config (ADR-0022)<br>• **E14.2** Architecture tests (ADR-0023)<br>• **E14.3** CD pipeline<br>• **E14.4** Quality gates Phase 3–4<br>• **T14.1** ADR-0022 implementation Accept (if not superseded)<br>• **T14.2** ADR-0023 architecture tests Accept<br>• **T14.3** Bootstrap module + config loader<br>• **T14.4** Arch tests: layer imports, port placement<br>• **T14.5** CD: build image → push → deploy staging<br>• **T14.6** Raise coverage fail_under in pyproject<br>• **T14.7** CI: docs-check required<br>• **T14.8** ADR-0038 deploy topology                                                                                                                                                 |       |             |             |         |      |         |
| **Sprint 15** · **v2.0.0 Production** · Gate: **G5 Production GO** · Tests: ≥300<br><br>• **E15.1** Production runbooks<br>• **E15.2** Backup & DR<br>• **E15.3** HA PostgreSQL guide<br>• **E15.4** Platform validation sign-off<br>• **E15.5** Release v2.0.0<br>• **T15.1** Write production runbook<br>• **T15.2** Configure backup automation staging<br>• **T15.3** Execute DR drill; document RPO/RTO<br>• **T15.4** Load test ATAM-PERF-001 (600 req/min target)<br>• **T15.5** Pen test or security checklist external<br>• **T15.6** Staging sign-off meeting<br>• **T15.7** Tag v2.0.0; CHANGELOG; release notes<br>• **T15.8** Update PRODUCT_VISION CS-05 status                                                                                                                       |       |             |             |         |      |         |

## Legend

- **E** = Épico · **T** = Task · **F** = Feature
- Move cards across columns during sprint execution (update this file or external board)
- One row per sprint; active sprint: move entire row cards progressively
- Link each card to factory pack: `SPRINT-NN-FACTORY.md`
- Daily standup: count Blocked + In Progress vs WIP limits

## Release Swimlanes

| Swimlane       | Sprints | Tag    |
| -------------- | ------- | ------ |
| **Pulse**      | 3–4     | v1.2.0 |
| **Identity**   | 5–6     | v1.3.0 |
| **Cognition**  | 7–9     | v1.4.0 |
| **Insight**    | 10–11   | v1.5.0 |
| **Production** | 12–15   | v2.0.0 |

## Sprint Close Checklist (TPM)

- [ ] All P0 cards in Done
- [ ] Factory pack DoD + DoT + DoRel (if release sprint)
- [ ] Kanban row archived to Done column
- [ ] Next sprint row moved to Ready
- [ ] Validation report linked in README
