# Plano Mestre de Implementação — PE AI Studio

## Metadados do Documento

| Campo                      | Valor                               |
| -------------------------- | ----------------------------------- |
| **Versão**                 | 1.0                                 |
| **Status**                 | **Oficial — Execution Authority**   |
| **Tipo**                   | Master Implementation Plan (MIP)    |
| **Arquitetura**            | v1.2 — **FROZEN** (CTO approved)    |
| **Baseline implementação** | **v1.1.0** (Sprint 2 complete)      |
| **Horizonte**              | v1.2.0 → v2.0.0                     |
| **Owner**                  | Chief Software Architect            |
| **Última revisão**         | 2026-07-23                          |
| **Audiência**              | CTO, Engineering Lead, Product, SRE |

**Referências:** [ROADMAP_2_0.md](ROADMAP_2_0.md) · [PLATFORM_EVOLUTION_PLAN.md](PLATFORM_EVOLUTION_PLAN.md) · [PRODUCT_VISION.md](PRODUCT_VISION.md) · [audits/ARCHITECTURE_EXECUTIVE_REVIEW.md](audits/ARCHITECTURE_EXECUTIVE_REVIEW.md) · [IMPLEMENTATION_VERSION.md](IMPLEMENTATION_VERSION.md)

**Regra:** Este documento governa **execução táctica por sprint**. O plano oficial de programa está em [MASTER_PROGRAM.md](MASTER_PROGRAM.md). Arquitetura **v1.2** está congelada. Alterações estruturais exigem ADR + CTO approval.

**Convenção Sprint:** 2 semanas · equipa core 4–6 engenheiros · 1 arquitecto part-time · SRE part-time a partir Sprint 10.

---

# Parte I — Visão Executiva

## 1. Propósito

Traduzir a arquitectura aprovada em **sequência executável de Sprints**, com dependências explícitas, gates de qualidade e releases SemVer, desde **v1.2 Pulse** (messaging) até **v2.0 Production** (SLA operacional).

## 2. Estado actual (baseline)

| Item            | Estado                                 |
| --------------- | -------------------------------------- |
| Release         | **v1.1.0** — Sprint 2 ✅               |
| BC implementado | `atlas/project_brain/` (4 layers)      |
| Use cases       | 8 application · **2 REST**             |
| Persistência    | InMemory, SQLite, PostgreSQL + Alembic |
| Eventos         | 9 domain events · **dispatch ❌**      |
| Auth            | ❌                                     |
| AI Gateway      | Scaffold vazio                         |
| Testes          | 173 (172 pass, 1 skip PG)              |
| CI              | Ruff, MyPy, pytest, import-linter      |

## 3. Mapa de releases

```mermaid
gantt
    title MIP — Timeline v1.2 → v2.0 (Sprints 3–15)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y

    section v1.2 Pulse
    Sprint 3-4 Messaging           :s3, 2026-08-01, 4w
    Milestone v1.2.0               :milestone, v12, 2026-08-29, 0d

    section v1.3 Identity
    Sprint 5-6 Authentication    :s5, 2026-09-01, 4w
    Milestone v1.3.0               :milestone, v13, 2026-09-29, 0d

    section v1.4 Cognition
    Sprint 7-9 AI + KM + Intent    :s7, 2026-10-01, 6w
    Milestone v1.4.0               :milestone, v14, 2026-11-14, 0d

    section v1.5 Insight
    Sprint 10-11 Observability     :s10, 2026-11-15, 4w
    Milestone v1.5.0               :milestone, v15, 2026-12-13, 0d

    section v2.0 Production
    Sprint 12-15 Production        :s12, 2026-12-15, 8w
    Milestone v2.0.0               :milestone, v20, 2027-02-07, 0d
```

| Release    | Codename   | Sprints | Tag alvo | Gate principal              |
| ---------- | ---------- | ------- | -------- | --------------------------- |
| **v1.2.0** | Pulse      | 3–4     | Ago 2026 | Eventos publicados pós-save |
| **v1.3.0** | Identity   | 5–6     | Set 2026 | JWT em todos endpoints      |
| **v1.4.0** | Cognition  | 7–9     | Nov 2026 | AI Gateway + ingestão E2E   |
| **v1.5.0** | Insight    | 10–11   | Dez 2026 | OTel + readiness            |
| **v2.0.0** | Production | 12–15   | Fev 2027 | Staging sign-off + SLA      |

_Datas indicativas; ajustar no sprint planning com velocity real._

## 4. Dependências arquitecturais (critical path)

```mermaid
flowchart LR
    V11[v1.1 Persistence ✅] --> ADR[ADR 0029-0030]
    ADR --> V12[v1.2 Messaging]
    V12 --> V13[v1.3 Auth]
    V13 --> V14[v1.4 AI + KM]
    V12 --> V14
    V13 --> V15[v1.5 Observability]
    V14 --> V15
    V15 --> V20[v2.0 Production]
    V12 --> V20
```

**Regra inviolável:** Nenhum Sprint inicia sem **Definition of Ready** do Sprint anterior + ADRs required **Accepted**.

## 5. KPIs executivos (por release)

| KPI             | v1.2 | v1.3 | v1.4 | v1.5   | v2.0   |
| --------------- | ---- | ---- | ---- | ------ | ------ |
| Testes (0 fail) | ≥175 | ≥190 | ≥240 | ≥260   | ≥300   |
| REST use cases  | 2    | 4    | 6    | 6      | **8**  |
| BCs activos     | 1    | 1–2  | 4    | 4      | 5+     |
| Security score  | —    | ≥60  | ≥65  | ≥70    | ≥75    |
| Event Health    | ≥70  | ≥75  | ≥80  | ≥80    | ≥85    |
| API p95 read    | —    | —    | —    | <250ms | <250ms |
| Availability    | —    | —    | —    | —      | ≥99.5% |

## 6. Riscos executivos

| Risco                | Mitigação                     | Owner     |
| -------------------- | ----------------------------- | --------- |
| Dual-write DB+bus    | Outbox ADR-0030               | Architect |
| Deploy sem auth      | v1.3 gate before pilot        | Security  |
| AI inline HTTP       | Queue-only rule Sprint 7      | AI Lead   |
| Scope creep multi-BC | 1 pilot BC rule v2.0          | PM        |
| Doc drift            | docs-check blocking Sprint 12 | Architect |

## 7. Governance de Sprint

| Artefacto                     | Responsável     | Quando       |
| ----------------------------- | --------------- | ------------ |
| Sprint planning               | Eng Lead        | Dia 1        |
| ADR acceptance                | Chief Architect | Antes código |
| `make ci` green               | Dev team        | Diário       |
| Sprint validation report      | Eng Lead        | Sprint close |
| IMPLEMENTATION_VERSION update | Tech Lead       | Sprint close |
| Tag SemVer                    | Release manager | Milestone    |

---

# Parte II — Visão Detalhada por Sprint

## Legenda de IDs

| Prefixo | Significado  |
| ------- | ------------ |
| **E**   | Épico        |
| **F**   | Feature      |
| **US**  | User Story   |
| **T**   | Task técnica |

**Coverage mínima:** domain + application **≥ 85%**; infrastructure **≥ 80%**; presentation **≥ 75%** (medido por módulo tocado no Sprint).

---

# Sprint 3 — ADR Pack & Event Foundation

| Campo            | Valor                |
| ---------------- | -------------------- |
| **Release alvo** | v1.2.0 (parte 1/2)   |
| **Duração**      | 2 semanas            |
| **Depende de**   | Sprint 2 ✅ (v1.1.0) |

## Objetivo

Acceptar ADRs de reconciliação e event publication; implementar ports e schema outbox **sem** activar bus completo.

## Épicos

| ID   | Épico                      | Owner          |
| ---- | -------------------------- | -------------- |
| E3.1 | ADR Reconciliation Pack    | Architect      |
| E3.2 | DomainEventPublisher port  | Application    |
| E3.3 | Outbox schema + repository | Infrastructure |
| E3.4 | Engineering hardening      | Platform       |

## Features

| ID   | Feature                                                          |
| ---- | ---------------------------------------------------------------- |
| F3.1 | ADR-0029 Event naming & ownership reconciliation                 |
| F3.2 | ADR-0030 Transactional outbox pattern                            |
| F3.3 | `DomainEventPublisher` application port                          |
| F3.4 | Outbox table Alembic migration                                   |
| F3.5 | Postgres service job in CI                                       |
| F3.6 | Architecture Index → Sprint 2 sync                               |
| F3.7 | Prod fail-fast: reject `memory` adapter when `PE_ENV=production` |

## User Stories

| ID    | Story                                                                                             | Prioridade |
| ----- | ------------------------------------------------------------------------------------------------- | ---------- |
| US3.1 | Como arquitecto, quero ADRs 0029–0030 Accepted para iniciar messaging sem ambiguidade de eventos. | P0         |
| US3.2 | Como engenheiro, quero publicar eventos via port após save sem importar broker no domínio.        | P0         |
| US3.3 | Como SRE, quero CI a validar PostgreSQL para detectar regressões de persistência.                 | P0         |
| US3.4 | Como developer, quero documentação de navegação actualizada (Sprint 2 truth).                     | P1         |

## Tasks

| ID    | Task                                                              |
| ----- | ----------------------------------------------------------------- |
| T3.1  | Draft + review ADR-0029 (canonical events, Geometry ownership)    |
| T3.2  | Draft + review ADR-0030 (outbox)                                  |
| T3.3  | Add `application/ports/domain_event_publisher.py`                 |
| T3.4  | Add `infrastructure/events/outbox/` model + repository            |
| T3.5  | Alembic revision `002_outbox_events`                              |
| T3.6  | GitHub Actions PostgreSQL service + `@pytest.mark.postgres` in CI |
| T3.7  | Update `architecture/README.md`, `GOVERNANCE.md` ADR count        |
| T3.8  | Add `pip-audit` to CI (warn-only)                                 |
| T3.9  | Unit tests: outbox insert, idempotency key                        |
| T3.10 | Update PRD-001 event names per ADR-0029                           |

## Dependências

| Upstream             | Status      |
| -------------------- | ----------- |
| Sprint 2 persistence | ✅ Required |
| ADR-0013             | ✅ Accepted |
| ADR-0028             | ✅ Accepted |

## Critérios de aceite

- [ ] ADR-0029 e ADR-0030 **Accepted** merged
- [ ] Outbox migration applies on SQLite + PostgreSQL
- [ ] `DomainEventPublisher` port defined; zero infra imports in application/domain
- [ ] CI runs postgres-marked tests (not skipped)
- [ ] `make ci` + `make docs-check` green

## Testes obrigatórios

| Tipo        | Escopo                                 |
| ----------- | -------------------------------------- |
| Unit        | Outbox repository, publisher port mock |
| Integration | Migration up/down on SQLite            |
| Contract    | Port placement import-linter           |
| CI          | Postgres service job pass              |

## Coverage mínima

| Módulo                     | Mínimo |
| -------------------------- | ------ |
| `infrastructure/events/`   | 80%    |
| `application/ports/` (new) | 90%    |

## Riscos

| Risco                     | Prob. | Mitigação              |
| ------------------------- | ----- | ---------------------- |
| ADR delay blocks Sprint 4 | Média | Time-box review 3 days |
| Outbox over-engineering   | Baixa | Minimal schema v1      |

## Definition of Ready (entrada)

- [x] v1.1.0 tagged / Sprint 2 validation approved
- [ ] CTO sign-off on ADR-0029 draft
- [ ] Team capacity allocated

## Definition of Done (saída)

- [ ] ADRs 0029–0030 Accepted
- [ ] Outbox schema merged; publisher port merged
- [ ] PG in CI green
- [ ] IMPLEMENTATION_VERSION → Sprint 3
- [ ] No REST/API breaking changes

---

# Sprint 4 — Pulse: In-Process Event Bus

| Campo            | Valor       |
| ---------------- | ----------- |
| **Release alvo** | **v1.2.0**  |
| **Duração**      | 2 semanas   |
| **Depende de**   | Sprint 3 ✅ |

## Objetivo

Activar dispatch de eventos pós-persistência via bus in-process; entregar ≥2 ACL handlers; fechar **v1.2.0 Pulse**.

## Épicos

| ID   | Épico                           |
| ---- | ------------------------------- |
| E4.1 | In-process event bus adapter    |
| E4.2 | Use case dispatch integration   |
| E4.3 | ACL cross-BC handlers           |
| E4.4 | ProcessedEventStore idempotency |
| E4.5 | Sprint 3 validation & release   |

## Features

| ID   | Feature                                          |
| ---- | ------------------------------------------------ |
| F4.1 | `InProcessEventBus` infrastructure adapter       |
| F4.2 | Outbox dispatcher (poll + publish)               |
| F4.3 | Replace `EventCollector` discard → publisher     |
| F4.4 | `DocumentRegisteredHandler` (KM stub)            |
| F4.5 | `ProjectBrainCreatedHandler` (Studio Brain stub) |
| F4.6 | `ProcessedEventStore`                            |
| F4.7 | `PE_EVENT_BUS_ADAPTER=in_process` config         |
| F4.8 | `SPRINT_3_VALIDATION.md` + tag v1.2.0            |

## User Stories

| ID    | Story                                                                                          |
| ----- | ---------------------------------------------------------------------------------------------- |
| US4.1 | Como Knowledge Model, quero receber `DocumentRegistered` via ACL para iniciar ingestão futura. |
| US4.2 | Como operador, quero que eventos sobrevivam restart (outbox) antes do dispatch.                |
| US4.3 | Como arquitecto, quero handler idempotente para reprocessamento seguro.                        |
| US4.4 | Como QA, quero teste integração UC → outbox → subscriber.                                      |

## Tasks

| ID    | Task                                                                                     |
| ----- | ---------------------------------------------------------------------------------------- |
| T4.1  | Implement `InProcessEventBus` + subscriber registry                                      |
| T4.2  | Implement outbox dispatcher worker (sync, in-process)                                    |
| T4.3  | Refactor all 8 use cases: save → outbox → dispatch                                       |
| T4.4  | KM stub: `atlas/knowledge_model/infrastructure/acl/document_registered_handler.py`       |
| T4.5  | Studio stub: `platform/studio_brain/infrastructure/acl/project_brain_created_handler.py` |
| T4.6  | `ProcessedEventStore` SQL table + repository                                             |
| T4.7  | Integration test: CreateProjectBrain → handler invoked                                   |
| T4.8  | Integration test: RegisterDocument → KM handler                                          |
| T4.9  | Expand import-linter: handlers cannot import foreign domain entities                     |
| T4.10 | Write `SPRINT_3_VALIDATION.md`; bump version 1.2.0; CHANGELOG                            |

## Dependências

| Upstream                         | Status   |
| -------------------------------- | -------- |
| Sprint 3 outbox + publisher port | Required |
| ADR-0029 event names             | Required |

## Critérios de aceite

- [ ] 100% write use cases emit events to outbox
- [ ] ≥1 integration test: subscriber receives `ProjectBrainCreated`
- [ ] ≥1 integration test: `DocumentRegistered` → KM handler
- [ ] Zero FastAPI/broker SDK in domain/application
- [ ] Idempotency test: duplicate event ignored
- [ ] Event Health audit target ≥70

## Testes obrigatórios

| Tipo        | Mínimo                                      |
| ----------- | ------------------------------------------- |
| Unit        | Bus, outbox dispatcher, ProcessedEventStore |
| Integration | 2 cross-BC handler paths                    |
| Regression  | All 175+ existing tests pass                |

## Coverage mínima

| Módulo                             | Mínimo |
| ---------------------------------- | ------ |
| `infrastructure/events/`           | 85%    |
| `application/use_cases/` (touched) | 85%    |

## Riscos

| Risco                            | Mitigação                       |
| -------------------------------- | ------------------------------- |
| Dual-write inconsistency         | Outbox same transaction as save |
| Handler imports foreign entities | ACL code review + linter        |
| Sync handler blocks request      | Accept v1.2; async workers v2.0 |

## Definition of Ready

- [ ] Sprint 3 DoD complete
- [ ] ADR-0029 Accepted
- [ ] Outbox migration applied in dev

## Definition of Done

- [ ] Tag **v1.2.0**
- [ ] `SPRINT_3_VALIDATION.md` approved
- [ ] Event Health ≥70
- [ ] IMPLEMENTATION_VERSION → Sprint 4 / v1.2

---

# Sprint 5 — Identity: Auth Foundation

| Campo            | Valor                |
| ---------------- | -------------------- |
| **Release alvo** | v1.3.0 (parte 1/2)   |
| **Duração**      | 2 semanas            |
| **Depende de**   | Sprint 4 ✅ (v1.2.0) |

## Objetivo

Accept ADR-0031/0032; implement JWT middleware; OpenAPI security scheme — **sem** ainda expandir REST surface.

## Épicos

| ID   | Épico               |
| ---- | ------------------- |
| E5.1 | Authentication ADRs |
| E5.2 | JWT middleware      |
| E5.3 | OpenAPI security    |
| E5.4 | Dev token tooling   |

## Features

| ID   | Feature                                |
| ---- | -------------------------------------- |
| F5.1 | ADR-0031 JWT strategy                  |
| F5.2 | ADR-0032 Authorization placement       |
| F5.3 | `AuthMiddleware` / FastAPI `Depends`   |
| F5.4 | Bearer scheme in OpenAPI               |
| F5.5 | `CurrentActor` presentation dependency |
| F5.6 | CLI/script: generate dev JWT           |
| F5.7 | Health endpoint remains public         |

## User Stories

| ID    | Story                                                                             |
| ----- | --------------------------------------------------------------------------------- |
| US5.1 | Como API consumer, recebo 401 sem token válido.                                   |
| US5.2 | Como arquitecto, authorship (domain) permanece separado de authentication (HTTP). |
| US5.3 | Como developer, gero token dev localmente para testes.                            |

## Tasks

| ID   | Task                                                       |
| ---- | ---------------------------------------------------------- |
| T5.1 | ADR-0031 draft + Accept                                    |
| T5.2 | ADR-0032 draft + Accept                                    |
| T5.3 | `presentation/auth/jwt_validator.py` infrastructure        |
| T5.4 | `get_current_actor()` Depends                              |
| T5.5 | Protect `/api/v1/project-brains/*` routes                  |
| T5.6 | OpenAPI `HTTPBearer` security scheme                       |
| T5.7 | Auth tests: 401 missing, 401 expired, 200 valid            |
| T5.8 | Verify AuthorshipGuard unchanged; AI author still rejected |
| T5.9 | DEVELOPMENT.md auth section                                |

## Dependências

| Upstream                                 | Status |
| ---------------------------------------- | ------ |
| v1.2.0 messaging (optional audit events) | ✅     |
| ADR-0015 authorship                      | ✅     |

## Critérios de aceite

- [ ] ADR-0031, 0032 Accepted
- [ ] Existing 2 endpoints return 401 without token
- [ ] Domain layer: zero `jwt`/`auth` imports
- [ ] OpenAPI shows security requirement

## Testes obrigatórios

| Tipo        | Escopo                          |
| ----------- | ------------------------------- |
| Integration | Auth matrix 401/403/200         |
| Unit        | JWT validator edge cases        |
| Regression  | AuthorshipGuard tests unchanged |

## Coverage mínima

| Módulo            | Mínimo |
| ----------------- | ------ |
| `api/auth/` (new) | 85%    |
| `api/routers/`    | 80%    |

## Riscos

| Risco                           | Mitigação                              |
| ------------------------------- | -------------------------------------- |
| JWT conflated with ActorId body | Remove `created_by` from body Sprint 6 |
| Auth logic in domain            | Import-linter rule                     |

## Definition of Ready

- [ ] v1.2.0 tagged
- [ ] JWT library selected in ADR-0031

## Definition of Done

- [ ] Middleware merged behind feature flag `PE_AUTH_ENABLED=true`
- [ ] Auth integration tests pass
- [ ] Security audit partial re-run ≥45

---

# Sprint 6 — Identity: Actor Injection & REST Expansion

| Campo            | Valor       |
| ---------------- | ----------- |
| **Release alvo** | **v1.3.0**  |
| **Duração**      | 2 semanas   |
| **Depende de**   | Sprint 5 ✅ |

## Objetivo

Inject `ActorId` from token; expand REST to 4/8 use cases; Human Actors scaffold; **external pilot gate**.

## Épicos

| ID   | Épico                 |
| ---- | --------------------- |
| E6.1 | Actor injection       |
| E6.2 | REST expansion        |
| E6.3 | Human Actors scaffold |
| E6.4 | Release v1.3.0        |

## Features

| ID   | Feature                                              |
| ---- | ---------------------------------------------------- |
| F6.1 | Remove client-supplied `created_by`; use token `sub` |
| F6.2 | POST `RegisterDocument` endpoint                     |
| F6.3 | POST `RecordDecision` endpoint                       |
| F6.4 | `HumanActor` entity + in-memory repo scaffold        |
| F6.5 | Auth enabled by default in non-dev                   |
| F6.6 | Migration guide for API consumers                    |
| F6.7 | `SPRINT_4_VALIDATION.md` + tag v1.3.0                |

## User Stories

| ID    | Story                                                                           |
| ----- | ------------------------------------------------------------------------------- |
| US6.1 | Como arquitecto autenticado, registo decisão com a minha identidade verificada. |
| US6.2 | Como escritório piloto, acedemos API multi-user com tokens individuais.         |
| US6.3 | Como security, spoofing de `created_by` é impossível.                           |

## Tasks

| ID   | Task                                                           |
| ---- | -------------------------------------------------------------- |
| T6.1 | Map JWT claims → `ActorId`                                     |
| T6.2 | Update `CreateProjectBrainRequest` — remove/limit `created_by` |
| T6.3 | Implement routers: RegisterDocument, RecordDecision            |
| T6.4 | `platform/human_actors/domain/entities/human_actor.py`         |
| T6.5 | Auth E2E tests for new endpoints                               |
| T6.6 | API breaking change notice in CHANGELOG                        |
| T6.7 | Security re-audit: target ≥60                                  |
| T6.8 | Sprint validation + tag v1.3.0                                 |

## Dependências

| Upstream                | Status   |
| ----------------------- | -------- |
| Sprint 5 JWT middleware | Required |

## Critérios de aceite

- [ ] 4/8 use cases on REST
- [ ] 100% endpoints require auth (except `/health`)
- [ ] Security Readiness ≥60
- [ ] Pilot-ready checklist signed by Architect

## Testes obrigatórios

| Tipo        | Mínimo                                     |
| ----------- | ------------------------------------------ |
| Integration | 4 endpoints × auth matrix                  |
| Unit        | New use case wiring                        |
| E2E         | Create → RegisterDoc → RecordDecision flow |

## Coverage mínima

| Módulo                               | Mínimo |
| ------------------------------------ | ------ |
| `api/routers/`                       | 85%    |
| `application/use_cases/` (4 exposed) | 85%    |

## Riscos

| Risco                | Mitigação                    |
| -------------------- | ---------------------------- |
| Breaking API clients | Migration guide + dev tokens |
| IAM scope creep      | PB endpoints only            |

## Definition of Ready

- [ ] Sprint 5 DoD
- [ ] Pilot office identified (KPI-P01)

## Definition of Done

- [ ] Tag **v1.3.0**
- [ ] External pilot **allowed** (VPN + auth)
- [ ] IMPLEMENTATION_VERSION → Sprint 6

---

# Sprint 7 — Cognition: AI Gateway Core

| Campo            | Valor                |
| ---------------- | -------------------- |
| **Release alvo** | v1.4.0 (parte 1/3)   |
| **Duração**      | 2 semanas            |
| **Depende de**   | Sprint 6 ✅ (v1.3.0) |

## Objetivo

Implementar núcleo `ai_gateway` (provider, prompts, router); ADR-0033; **zero** pipeline ingestão ainda.

## Épicos

| ID   | Épico                      |
| ---- | -------------------------- |
| E7.1 | AI Gateway core            |
| E7.2 | Provider abstraction       |
| E7.3 | Prompt Manager v1          |
| E7.4 | Import-linter AI contracts |

## Features

| ID   | Feature                                         |
| ---- | ----------------------------------------------- |
| F7.1 | ADR-0033 LLM provider contract                  |
| F7.2 | `LLMCompletionPort` + OpenAI adapter            |
| F7.3 | `EmbeddingPort` + OpenAI adapter                |
| F7.4 | `PromptManager` (versioned prompts file/config) |
| F7.5 | `ModelRouter` (single provider v1)              |
| F7.6 | Gateway integration tests (mock provider)       |
| F7.7 | Cost ledger stub (token counting)               |

## User Stories

| ID    | Story                                               |
| ----- | --------------------------------------------------- |
| US7.1 | Como platform, chamo LLM apenas via ai_gateway.     |
| US7.2 | Como ML eng, versiono prompts sem deploy de código. |
| US7.3 | Como arquitecto, domain não importa OpenAI SDK.     |

## Tasks

| ID   | Task                                                |
| ---- | --------------------------------------------------- |
| T7.1 | ADR-0033 Accept                                     |
| T7.2 | `ai_gateway/domain/ports/` — completion, embedding  |
| T7.3 | `ai_gateway/infrastructure/providers/openai/`       |
| T7.4 | `ai_gateway/application/prompt_manager.py`          |
| T7.5 | Unit tests with mocked HTTP                         |
| T7.6 | Import-linter: verify no ai_gateway in atlas.domain |
| T7.7 | Document env: `OPENAI_API_KEY`, rate limits         |

## Dependências

| Upstream                          | Status   |
| --------------------------------- | -------- |
| v1.3.0 auth (AI calls need actor) | Required |
| ADR-0014                          | ✅       |

## Critérios de aceite

- [ ] ADR-0033 Accepted
- [ ] Completion + embedding ports callable from application layer via gateway
- [ ] Zero OpenAI SDK outside `ai_gateway/infrastructure/`

## Testes obrigatórios

| Tipo        | Escopo                                             |
| ----------- | -------------------------------------------------- |
| Unit        | Provider mock, prompt manager                      |
| Contract    | import-linter ai_gateway isolation                 |
| Integration | Gateway smoke with test API key (optional nightly) |

## Coverage mínima

| Módulo        | Mínimo |
| ------------- | ------ |
| `ai_gateway/` | 80%    |

## Riscos

| Risco           | Mitigação                     |
| --------------- | ----------------------------- |
| API key leakage | Secrets via env; never commit |
| Vendor lock-in  | Port abstraction per ADR      |

## Definition of Ready

- [ ] v1.3.0 tagged
- [ ] OpenAI account + budget cap configured

## Definition of Done

- [ ] Gateway core merged; no production ingestion yet
- [ ] AI Readiness design portion ≥65

---

# Sprint 8 — Cognition: Knowledge Model BC

| Campo            | Valor              |
| ---------------- | ------------------ |
| **Release alvo** | v1.4.0 (parte 2/3) |
| **Duração**      | 2 semanas          |
| **Depende de**   | Sprint 7 ✅        |

## Objetivo

Implementar Knowledge Model BC (domain + application + infra); ACL handlers live; PgVector scaffold; ingestão **async queue stub**.

## Épicos

| ID   | Épico                            |
| ---- | -------------------------------- |
| E8.1 | Knowledge Model 4-layer          |
| E8.2 | ACL handlers PB ↔ KM             |
| E8.3 | Document ingestion orchestration |
| E8.4 | Vector store scaffold            |

## Features

| ID   | Feature                                                 |
| ---- | ------------------------------------------------------- |
| F8.1 | ADR-0034 ingestion boundaries                           |
| F8.2 | `KnowledgeScope` VO + `KnowledgeItem` AR                |
| F8.3 | `AddKnowledgeItem`, `ExtractKnowledgeFromDocument` UCs  |
| F8.4 | `KnowledgeItemAdded` event                              |
| F8.5 | Live `DocumentRegisteredHandler` → ingest command       |
| F8.6 | `KnowledgeItemAddedHandler` → PB `KnowledgeScopeRef`    |
| F8.7 | In-process job queue for extraction (not HTTP blocking) |
| F8.8 | PgVector extension migration                            |
| F8.9 | `KnowledgeScopeRef` VO on ProjectBrain                  |

## User Stories

| ID    | Story                                                                        |
| ----- | ---------------------------------------------------------------------------- |
| US8.1 | Como arquitecto, registo documento e ingestão corre em background.           |
| US8.2 | Como KM, extraio metadata/constraints com IA e publico `KnowledgeItemAdded`. |
| US8.3 | Como PB, actualizo referência ao scope sem importar entidades KM.            |

## Tasks

| ID   | Task                                                      |
| ---- | --------------------------------------------------------- |
| T8.1 | ADR-0034 Accept                                           |
| T8.2 | KM domain model per PRD-002                               |
| T8.3 | KM repositories + Alembic tables                          |
| T8.4 | Extraction orchestration UC → ai_gateway                  |
| T8.5 | Human review gate `REQUIRES_REVIEW` status                |
| T8.6 | ACL handlers replace stubs from Sprint 4                  |
| T8.7 | PB migration: optional `knowledge_scope_ref` in snapshot  |
| T8.8 | Integration test: doc register → extract → event → PB ref |
| T8.9 | POST ingestion trigger endpoint (202 Accepted)            |

## Dependências

| Upstream            | Status   |
| ------------------- | -------- |
| Sprint 7 AI Gateway | Required |
| Sprint 4 event bus  | Required |
| v1.3 auth           | Required |

## Critérios de aceite

- [ ] E2E: RegisterDocument → async extract → KnowledgeItemAdded → PB ref
- [ ] Extraction returns in <15s p95 OR 202 async (never block >60s)
- [ ] ACL: zero foreign entity imports in handlers

## Testes obrigatórios

| Tipo        | Mínimo                         |
| ----------- | ------------------------------ |
| Unit        | KM domain, extraction UC       |
| Integration | Full ingestion path (mock LLM) |
| ACL         | Handler contract tests         |

## Coverage mínima

| Módulo                   | Mínimo                |
| ------------------------ | --------------------- |
| `atlas/knowledge_model/` | 85% domain, 80% infra |

## Riscos

| Risco                    | Mitigação                 |
| ------------------------ | ------------------------- |
| AI cost overrun          | Daily cap stub            |
| Hallucinated constraints | Confidence + human review |
| KM/PB sync               | Idempotent handlers       |

## Definition of Ready

- [ ] Sprint 7 Gateway operational
- [ ] PRD-002 reviewed

## Definition of Done

- [ ] KM BC pilot functional
- [ ] Tests ≥210 total

---

# Sprint 9 — Cognition: Intent Engine & v1.4 Release

| Campo            | Valor       |
| ---------------- | ----------- |
| **Release alvo** | **v1.4.0**  |
| **Duração**      | 2 semanas   |
| **Depende de**   | Sprint 8 ✅ |

## Objetivo

Intent Engine BC; REST 6/8; Context Builder v1; fechar **v1.4.0 Cognition**.

## Épicos

| ID   | Épico              |
| ---- | ------------------ |
| E9.1 | Intent Engine BC   |
| E9.2 | Context Builder v1 |
| E9.3 | REST 6/8           |
| E9.4 | Release v1.4.0     |

## Features

| ID   | Feature                                                |
| ---- | ------------------------------------------------------ |
| F9.1 | `IntentCollection` AR + `IntentDeclared` event         |
| F9.2 | `DeclareIntent`, `DecomposeIntent` UCs                 |
| F9.3 | `IntentDeclaredHandler` → PB `IntentCollectionRef`     |
| F9.4 | Context Builder: PB snapshot ACL + basic RAG           |
| F9.5 | POST `AddConstraint`, POST `AdvanceWorkflow` endpoints |
| F9.6 | Cost Optimizer v1 (studio daily cap)                   |
| F9.7 | `SPRINT_5_VALIDATION.md` + tag v1.4.0                  |

## User Stories

| ID    | Story                                                                               |
| ----- | ----------------------------------------------------------------------------------- |
| US9.1 | Como arquitecto, declaro intent e recebo goals decompostos para confirmação humana. |
| US9.2 | Como platform, construo context bundle para LLM sem expor agregado completo.        |

## Tasks

| ID   | Task                                    |
| ---- | --------------------------------------- |
| T9.1 | IE domain per PRD-004                   |
| T9.2 | Decomposer UC → ai_gateway              |
| T9.3 | Human confirm flow for goals            |
| T9.4 | Context Builder implementation          |
| T9.5 | Routers: AddConstraint, AdvanceWorkflow |
| T9.6 | E2E intent flow test                    |
| T9.7 | AI Readiness re-audit target ≥55        |
| T9.8 | Sprint validation + release             |

## Dependências

| Upstream              | Status   |
| --------------------- | -------- |
| Sprint 8 KM + Gateway | Required |

## Critérios de aceite

- [ ] 6/8 REST use cases
- [ ] All AI via gateway; AuthorshipGuard under AI flows
- [ ] ≥240 tests; KPI-P03 ready (3 docs/project)
- [ ] Tag **v1.4.0**

## Testes obrigatórios

| Tipo        | Mínimo                       |
| ----------- | ---------------------------- |
| E2E         | Ingestion + intent decompose |
| Integration | Context builder + RAG mock   |
| Auth        | All 6 endpoints protected    |

## Coverage mínima

| Módulo                 | Mínimo |
| ---------------------- | ------ |
| `atlas/intent_engine/` | 85%    |
| `ai_gateway/context/`  | 75%    |

## Riscos

| Risco           | Mitigação             |
| --------------- | --------------------- |
| RAG scope creep | Basic top-k only v1.4 |
| Intent quality  | Human confirm gate    |

## Definition of Ready

- [ ] Sprint 8 DoD
- [ ] PRD-004 signed off

## Definition of Done

- [ ] Tag **v1.4.0**
- [ ] AI Readiness ≥55
- [ ] Pilot: document ingestion operational

---

# Sprint 10 — Insight: Observability Core

| Campo            | Valor                |
| ---------------- | -------------------- |
| **Release alvo** | v1.5.0 (parte 1/2)   |
| **Duração**      | 2 semanas            |
| **Depende de**   | Sprint 9 ✅ (v1.4.0) |

## Objetivo

OpenTelemetry middleware; structured logging; `/ready` endpoint; ADR-0035/0036.

## Épicos

| ID    | Épico                     |
| ----- | ------------------------- |
| E10.1 | OpenTelemetry integration |
| E10.2 | Structured logging        |
| E10.3 | Health readiness          |
| E10.4 | Dockerfile v1             |

## Features

| ID    | Feature                                    |
| ----- | ------------------------------------------ |
| F10.1 | ADR-0035 Observability stack               |
| F10.2 | ADR-0036 Correlation propagation           |
| F10.3 | OTel FastAPI middleware                    |
| F10.4 | JSON logs + `correlation_id`               |
| F10.5 | `/health/live` + `/health/ready` (DB ping) |
| F10.6 | `configure_logging()` wired at startup     |
| F10.7 | Dockerfile + docker-compose staging        |
| F10.8 | Migrations as init job (not app startup)   |

## User Stories

| ID     | Story                                                           |
| ------ | --------------------------------------------------------------- |
| US10.1 | Como SRE, distingo liveness de readiness (DB down = not ready). |
| US10.2 | Como eng, traces correlacionam request → UC → DB.               |

## Tasks

| ID    | Task                                                  |
| ----- | ----------------------------------------------------- |
| T10.1 | ADRs 0035–0036 Accept                                 |
| T10.2 | OTel middleware + exporter config                     |
| T10.3 | Span per use case (presentation/infrastructure)       |
| T10.4 | Readiness checks PostgreSQL                           |
| T10.5 | Refactor: `run_migrations_on_init=false` prod default |
| T10.6 | Dockerfile multi-stage                                |
| T10.7 | Disable `/docs` when `PE_ENV=production`              |

## Dependências

| Upstream                 | Status   |
| ------------------------ | -------- |
| v1.4.0 (auth + AI spans) | Required |

## Critérios de aceite

- [ ] Trace ID in 100% request logs (sampled OK)
- [ ] `/ready` fails when DB unreachable
- [ ] Zero OTel in domain layer

## Testes obrigatórios

| Tipo        | Escopo                |
| ----------- | --------------------- |
| Integration | Readiness probe tests |
| Unit        | Logging format        |

## Coverage mínima

| Módulo            | Mínimo |
| ----------------- | ------ |
| `api/middleware/` | 80%    |

## Riscos

| Risco                 | Mitigação            |
| --------------------- | -------------------- |
| OTel perf overhead    | 10% sampling prod    |
| Cardinality explosion | Label discipline doc |

## Definition of Ready

- [ ] v1.4.0 tagged
- [ ] Staging environment defined

## Definition of Done

- [ ] Container builds and runs locally
- [ ] Observability runbook draft

---

# Sprint 11 — Insight: AI Telemetry & v1.5 Release

| Campo            | Valor        |
| ---------------- | ------------ |
| **Release alvo** | **v1.5.0**   |
| **Duração**      | 2 semanas    |
| **Depende de**   | Sprint 10 ✅ |

## Objetivo

AI Gateway metrics; fallback router; event bus metrics; Design Critic scaffold; **v1.5.0**.

## Épicos

| ID    | Épico                  |
| ----- | ---------------------- |
| E11.1 | AI telemetry           |
| E11.2 | Fallback router        |
| E11.3 | Event metrics          |
| E11.4 | Design Critic scaffold |
| E11.5 | Release v1.5.0         |

## Features

| ID    | Feature                                         |
| ----- | ----------------------------------------------- |
| F11.1 | AI spans: tokens, cost, latency                 |
| F11.2 | Fallback Router (OpenAI → Anthropic/OpenRouter) |
| F11.3 | Event dispatch lag metrics                      |
| F11.4 | Design Critic domain scaffold (1 dimension)     |
| F11.5 | Golden eval pipeline for prompts (CI nightly)   |
| F11.6 | Grafana/dashboard JSON export                   |
| F11.7 | `SPRINT_6_VALIDATION.md` + tag v1.5.0           |

## User Stories

| ID     | Story                                                   |
| ------ | ------------------------------------------------------- |
| US11.1 | Como operador, vejo custo AI por studio em dashboard.   |
| US11.2 | Como platform, failover automático quando provider 429. |

## Tasks

| ID    | Task                                          |
| ----- | --------------------------------------------- |
| T11.1 | Instrument ai_gateway with OTel               |
| T11.2 | Fallback chain implementation                 |
| T11.3 | Prometheus metrics endpoint (optional)        |
| T11.4 | DC domain: `CritiquePublished` event scaffold |
| T11.5 | Load test baseline ATAM-LAT-001               |
| T11.6 | Performance re-audit target ≥45               |
| T11.7 | Sprint validation + release                   |

## Dependências

| Upstream       | Status   |
| -------------- | -------- |
| Sprint 10 OTel | Required |

## Critérios de aceite

- [ ] API p95 read measured <250ms (small aggregate)
- [ ] AI fallback drill ≥90% success
- [ ] Trace coverage ≥95% requests
- [ ] Tag **v1.5.0**

## Testes obrigatórios

| Tipo        | Mínimo                    |
| ----------- | ------------------------- |
| Integration | Fallback mock drill       |
| Load        | Baseline k6/glocust smoke |
| Regression  | ≥260 tests                |

## Coverage mínima

| Módulo        | Mínimo |
| ------------- | ------ |
| `ai_gateway/` | 82%    |

## Definition of Ready

- [ ] Sprint 10 DoD
- [ ] Secondary provider API keys

## Definition of Done

- [ ] Tag **v1.5.0**
- [ ] Staging deployment successful (manual)
- [ ] KPI-O04 measurable

---

# Sprint 12 — Production: Broker & Workers

| Campo            | Valor                 |
| ---------------- | --------------------- |
| **Release alvo** | v2.0.0 (parte 1/4)    |
| **Duração**      | 2 semanas             |
| **Depende de**   | Sprint 11 ✅ (v1.5.0) |

## Objetivo

Message broker adapter; background workers; ADR-0037; migrate in-process queue to broker.

## Épicos

| ID    | Épico                 |
| ----- | --------------------- |
| E12.1 | Message broker        |
| E12.2 | Worker processes      |
| E12.3 | Outbox → broker relay |
| E12.4 | DLQ v1                |

## Features

| ID    | Feature                                    |
| ----- | ------------------------------------------ |
| F12.1 | ADR-0037 Broker selection (Redis/RabbitMQ) |
| F12.2 | `MessageBrokerEventBus` adapter            |
| F12.3 | Worker: outbox relay                       |
| F12.4 | Worker: ingestion jobs                     |
| F12.5 | DLQ table + admin inspect CLI              |
| F12.6 | docker-compose with broker                 |

## User Stories

| ID     | Story                                                   |
| ------ | ------------------------------------------------------- |
| US12.1 | Como platform, jobs de ingestão sobrevivem restart API. |
| US12.2 | Como SRE, inspeciono DLQ para eventos falhados.         |

## Tasks

| ID    | Task                                               |
| ----- | -------------------------------------------------- |
| T12.1 | ADR-0037 Accept                                    |
| T12.2 | Broker adapter implementation                      |
| T12.3 | Worker entrypoint `python -m workers.outbox_relay` |
| T12.4 | Worker entrypoint `python -m workers.ingestion`    |
| T12.5 | DLQ infrastructure                                 |
| T12.6 | Integration test: broker round-trip                |
| T12.7 | Event Health target ≥80                            |

## Dependências

| Upstream             | Status   |
| -------------------- | -------- |
| v1.5.0 observability | Required |
| v1.2 outbox          | Required |

## Critérios de aceite

- [ ] Ingestion fully async via worker
- [ ] Event lag p95 <5s in staging smoke
- [ ] DLQ captures failed handlers

## Testes obrigatórios

| Tipo        | Escopo                    |
| ----------- | ------------------------- |
| Integration | Broker + worker           |
| Chaos       | Worker kill → job retries |

## Coverage mínima

| Módulo                   | Mínimo |
| ------------------------ | ------ |
| `workers/`               | 80%    |
| `infrastructure/events/` | 88%    |

## Definition of Ready

- [ ] v1.5.0 tagged
- [ ] Broker infra provisioned staging

## Definition of Done

- [ ] Broker path works in docker-compose staging

---

# Sprint 13 — Production: Full REST & Workflow Extract

| Campo            | Valor              |
| ---------------- | ------------------ |
| **Release alvo** | v2.0.0 (parte 2/4) |
| **Duração**      | 2 semanas          |
| **Depende de**   | Sprint 12 ✅       |

## Objetivo

8/8 REST use cases; extract WorkflowGatekeeper to `platform/workflow/`; ADR workflow ownership.

## Épicos

| ID    | Épico                      |
| ----- | -------------------------- |
| E13.1 | REST completeness          |
| E13.2 | Workflow BC extract (D-01) |
| E13.3 | Async job status API       |

## Features

| ID    | Feature                                                   |
| ----- | --------------------------------------------------------- |
| F13.1 | POST ScheduleMeeting, POST CompleteTask endpoints         |
| F13.2 | `platform/workflow/` domain: `WorkflowGatekeeper` service |
| F13.3 | PB delegates gate checks to workflow port                 |
| F13.4 | GET `/api/v1/jobs/{id}` status                            |
| F13.5 | ADR workflow extraction decision                          |
| F13.6 | OpenAPI complete 8 use cases                              |

## User Stories

| ID     | Story                                                |
| ------ | ---------------------------------------------------- |
| US13.1 | Como arquitecto, completo workflow completo via API. |
| US13.2 | Como arquitecto, consulto status de job de ingestão. |

## Tasks

| ID    | Task                            |
| ----- | ------------------------------- |
| T13.1 | ADR: Workflow extraction Accept |
| T13.2 | Workflow domain service + port  |
| T13.3 | Refactor PB to use WorkflowPort |
| T13.4 | Remaining 2 REST routers        |
| T13.5 | Job status store + endpoint     |
| T13.6 | API integration test suite 8/8  |

## Dependências

| Upstream          | Status   |
| ----------------- | -------- |
| Sprint 12 workers | Required |
| ADR-0016 workflow | ✅       |

## Critérios de aceite

- [ ] 8/8 use cases exposed REST
- [ ] WorkflowGatekeeper callable from PB via port
- [ ] Domain PB: no inline gate logic (delegated)

## Testes obrigatórios

| Tipo        | Mínimo                    |
| ----------- | ------------------------- |
| Integration | 8 endpoint suite          |
| Unit        | Workflow gatekeeper rules |

## Coverage mínima

| Módulo               | Mínimo |
| -------------------- | ------ |
| `platform/workflow/` | 85%    |
| `api/routers/`       | 90%    |

## Definition of Ready

- [ ] Sprint 12 DoD
- [ ] Workflow extraction ADR reviewed

## Definition of Done

- [ ] REST surface complete
- [ ] Tests ≥280

---

# Sprint 14 — Production: Bootstrap, Arch Tests & CD

| Campo            | Valor              |
| ---------------- | ------------------ |
| **Release alvo** | v2.0.0 (parte 3/4) |
| **Duração**      | 2 semanas          |
| **Depende de**   | Sprint 13 ✅       |

## Objetivo

`src/bootstrap/` unified config; architecture tests blocking CI; CD pipeline staging.

## Épicos

| ID    | Épico                         |
| ----- | ----------------------------- |
| E14.1 | Bootstrap & config (ADR-0022) |
| E14.2 | Architecture tests (ADR-0023) |
| E14.3 | CD pipeline                   |
| E14.4 | Quality gates Phase 3–4       |

## Features

| ID    | Feature                                       |
| ----- | --------------------------------------------- |
| F14.1 | `src/bootstrap/` composition root             |
| F14.2 | YAML config replaces env-only interim         |
| F14.3 | `tests/architecture/` suite                   |
| F14.4 | GitHub Actions deploy staging workflow        |
| F14.5 | Coverage thresholds blocking CI (domain ≥85%) |
| F14.6 | docs-check blocking (not warn-only)           |
| F14.7 | pip-audit blocking                            |
| F14.8 | Studio Brain firm aggregate scaffold          |

## User Stories

| ID     | Story                                               |
| ------ | --------------------------------------------------- |
| US14.1 | Como SRE, deploy staging via pipeline automatizado. |
| US14.2 | Como arquitecto, CI bloqueia violações de camada.   |

## Tasks

| ID    | Task                                               |
| ----- | -------------------------------------------------- |
| T14.1 | ADR-0022 implementation Accept (if not superseded) |
| T14.2 | ADR-0023 architecture tests Accept                 |
| T14.3 | Bootstrap module + config loader                   |
| T14.4 | Arch tests: layer imports, port placement          |
| T14.5 | CD: build image → push → deploy staging            |
| T14.6 | Raise coverage fail_under in pyproject             |
| T14.7 | CI: docs-check required                            |
| T14.8 | ADR-0038 deploy topology                           |

## Dependências

| Upstream             | Status   |
| -------------------- | -------- |
| Sprint 13 full API   | Required |
| Sprint 10 Dockerfile | Required |

## Critérios de aceite

- [ ] Staging deploy via CI green
- [ ] Architecture tests block PR on violation
- [ ] Coverage gate enforced

## Testes obrigatórios

| Tipo         | Escopo                      |
| ------------ | --------------------------- |
| Architecture | Layer rules, ADR compliance |
| Smoke        | Post-deploy staging health  |

## Coverage mínima

| Módulo                    | Mínimo           |
| ------------------------- | ---------------- |
| Global domain+application | **85%** blocking |

## Definition of Ready

- [ ] Sprint 13 DoD
- [ ] Staging K8s/VM target defined (ADR-0038)

## Definition of Done

- [ ] CD pipeline operational
- [ ] Arch tests in CI required check

---

# Sprint 15 — Production: DR, Runbooks & v2.0 Release

| Campo            | Valor        |
| ---------------- | ------------ |
| **Release alvo** | **v2.0.0**   |
| **Duração**      | 2 semanas    |
| **Depende de**   | Sprint 14 ✅ |

## Objetivo

Production runbooks; backup PITR; DR drill; staging sign-off; **tag v2.0.0**; SLA 99.5% ready.

## Épicos

| ID    | Épico                        |
| ----- | ---------------------------- |
| E15.1 | Production runbooks          |
| E15.2 | Backup & DR                  |
| E15.3 | HA PostgreSQL guide          |
| E15.4 | Platform validation sign-off |
| E15.5 | Release v2.0.0               |

## Features

| ID    | Feature                                  |
| ----- | ---------------------------------------- |
| F15.1 | ADR-0039 Job orchestration (if not done) |
| F15.2 | Production deployment guide              |
| F15.3 | PostgreSQL backup + PITR runbook         |
| F15.4 | Rollback drill (<30 min KPI-O03)         |
| F15.5 | HA: primary + read replica config doc    |
| F15.6 | `SPRINT_7_VALIDATION.md` platform report |
| F15.7 | Security re-audit target ≥75             |
| F15.8 | Production Readiness re-audit target ≥70 |
| F15.9 | ORION/NEXUS adapter stub (optional POC)  |

## User Stories

| ID     | Story                                            |
| ------ | ------------------------------------------------ |
| US15.1 | Como CTO, assino staging sign-off para produção. |
| US15.2 | Como SRE, restauro DB em drill trimestral.       |

## Tasks

| ID    | Task                                         |
| ----- | -------------------------------------------- |
| T15.1 | Write production runbook                     |
| T15.2 | Configure backup automation staging          |
| T15.3 | Execute DR drill; document RPO/RTO           |
| T15.4 | Load test ATAM-PERF-001 (600 req/min target) |
| T15.5 | Pen test or security checklist external      |
| T15.6 | Staging sign-off meeting                     |
| T15.7 | Tag v2.0.0; CHANGELOG; release notes         |
| T15.8 | Update PRODUCT_VISION CS-05 status           |

## Dependências

| Upstream            | Status   |
| ------------------- | -------- |
| Sprint 14 CD        | Required |
| All v1.x milestones | Required |

## Critérios de aceite

- [ ] Availability target validated staging (≥99.5% simulated)
- [ ] DR drill completed; RPO/RTO documented
- [ ] Production Readiness ≥70
- [ ] Security ≥75
- [ ] KPI-P01: ≥3 pilot projects ready
- [ ] Tag **v2.0.0**

## Testes obrigatórios

| Tipo            | Escopo                 |
| --------------- | ---------------------- |
| Load            | ATAM-PERF-001          |
| DR              | Backup restore drill   |
| Full regression | ≥300 tests             |
| Smoke prod      | Post-release checklist |

## Coverage mínima

| Módulo | Mínimo                     |
| ------ | -------------------------- |
| Global | **85%** domain+application |

## Riscos

| Risco                        | Mitigação            |
| ---------------------------- | -------------------- |
| Production without DR tested | Drill mandatory gate |
| Scope creep ORION/NEXUS      | Optional POC only    |

## Definition of Ready

- [ ] Sprint 14 DoD
- [ ] SRE assigned for drill

## Definition of Done

- [ ] Tag **v2.0.0**
- [ ] **Production GO** (not pilot — full SLA)
- [ ] IMPLEMENTATION_VERSION → Sprint 15 / v2.0
- [ ] Architecture review: elevate to **ARCHITECTURE APPROVED** pleno

---

# Parte III — Timeline Completa v1.2 → v2.0

## Tabela consolidada

| Sprint | Semanas | Calendário* | Release    | Entregável-chave        | Testes | REST UC |
| ------ | ------- | ----------- | ---------- | ----------------------- | ------ | ------- |
| **3**  | W1–W2   | Ago W1      | —          | ADR 0029–0030, outbox   | ≥175   | 2       |
| **4**  | W3–W4   | Ago W3      | **v1.2.0** | Event bus + handlers    | ≥175   | 2       |
| **5**  | W5–W6   | Set W1      | —          | JWT middleware          | ≥185   | 2       |
| **6**  | W7–W8   | Set W3      | **v1.3.0** | Auth + 4 REST           | ≥190   | 4       |
| **7**  | W9–W10  | Out W1      | —          | AI Gateway core         | ≥200   | 4       |
| **8**  | W11–W12 | Out W3      | —          | Knowledge Model BC      | ≥220   | 4       |
| **9**  | W13–W14 | Nov W1      | **v1.4.0** | Intent + 6 REST         | ≥240   | 6       |
| **10** | W15–W16 | Nov W3      | —          | OTel + Dockerfile       | ≥250   | 6       |
| **11** | W17–W18 | Dez W1      | **v1.5.0** | AI telemetry + fallback | ≥260   | 6       |
| **12** | W19–W20 | Dez W3      | —          | Message broker          | ≥270   | 6       |
| **13** | W21–W22 | Jan W1      | —          | 8 REST + Workflow       | ≥280   | **8**   |
| **14** | W23–W24 | Jan W3      | —          | Bootstrap + CD          | ≥290   | 8       |
| **15** | W25–W26 | Fev W1      | **v2.0.0** | DR + prod sign-off      | ≥300   | 8       |

_Calendário indicativo a partir 2026-08-01. Buffer de 2 semanas recomendado entre v1.5 e v2.0 para feriados/risco._

## ADR Forecast (execução)

| ADR                           | Sprint | Status         |
| ----------------------------- | ------ | -------------- |
| ADR-0029 Event reconciliation | 3      | Required       |
| ADR-0030 Outbox               | 3      | Required       |
| ADR-0031 JWT strategy         | 5      | Required       |
| ADR-0032 Authz placement      | 5      | Required       |
| ADR-0033 LLM provider         | 7      | Required       |
| ADR-0034 Ingestion boundaries | 8      | Required       |
| ADR-0035 Observability        | 10     | Required       |
| ADR-0036 Correlation          | 10     | Required       |
| ADR-0037 Message broker       | 12     | Required       |
| ADR-0038 Deploy topology      | 14     | Required       |
| ADR-0039 Job orchestration    | 12–15  | Likely         |
| ADR-0022 Bootstrap            | 14     | Implementation |
| ADR-0023 Arch tests           | 14     | Implementation |

## Milestone Gates

| Gate                  | Sprint | Criteria                |
| --------------------- | ------ | ----------------------- |
| **G1** Messaging live | 4      | Event Health ≥70        |
| **G2** External pilot | 6      | Security ≥60, auth 100% |
| **G3** AI pilot       | 9      | Ingestion E2E, AI ≥55   |
| **G4** Staging ops    | 11     | OTel, p95 measured      |
| **G5** Production     | 15     | Prod readiness ≥70, SLA |

## Equipa recomendada

| Papel             | Sprints 3–9 | Sprints 10–15 |
| ----------------- | ----------- | ------------- |
| Backend engineers | 4           | 4             |
| Platform/SRE      | 0.5         | 1             |
| Architect         | 0.5         | 0.5           |
| ML/AI engineer    | 0.5 (7–9)   | 0.5           |
| QA                | 0.5         | 1             |

## Document History

| Version | Date       | Changes                                      |
| ------- | ---------- | -------------------------------------------- |
| 1.0     | 2026-07-23 | Initial Master Implementation Plan v1.2→v2.0 |

---

**Aprovação:**

| Role                     | Name | Date | Signature |
| ------------------------ | ---- | ---- | --------- |
| Chief Software Architect |      |      |           |
| CTO                      |      |      |           |
| Engineering Lead         |      |      |           |
