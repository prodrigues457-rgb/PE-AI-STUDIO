# PE AI Studio — Matriz Definitiva de Testes

## Document Control

| Field                     | Value                                      |
| ------------------------- | ------------------------------------------ |
| **Matrix ID**             | TMX-PEAI-2026                              |
| **Version**               | 1.0                                        |
| **Status**                | **Active — Authoritative Test Matrix**     |
| **Architecture Baseline** | v1.2 (frozen)                              |
| **Owner**                 | Principal Test Architect                   |
| **Last Reviewed**         | 2026-07-23                                 |
| **Audience**              | QA, engineers, reviewers, release managers |

**Autoridade:** Matriz **definitiva** Componente × Teste. Complementa [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) (ENG07) e [TESTING_STRATEGY.md](TESTING_STRATEGY.md) e [QUALITY_GATES_REGISTRY.md](../governance/QUALITY_GATES_REGISTRY.md). Nenhum componente entra em produção sem cumprir a matriz aplicável.

**Legenda implementação:** ✅ Implemented · 🔶 Partial · 📋 Scaffold · 🎯 Planned (MEP)

**Legenda obrigatoriedade teste:** **M** Mandatory blocking · **A** Advisory · **P** Planned activation · **—** Not applicable

---

## 1. Perfil padrão (campos)

Cada componente abaixo define:

| Campo                     | Descrição                                |
| ------------------------- | ---------------------------------------- |
| **Tipos obrigatórios**    | Test types required before merge/release |
| **Cobertura mín.**        | Line/branch % target                     |
| **Framework**             | Primary test framework                   |
| **Ferramenta**            | Tools & runners                          |
| **Quando executar**       | PR / nightly / weekly / release          |
| **Pipeline**              | CI job or manual gate                    |
| **Critério aprovação**    | Pass condition for component             |
| **Mutation Score**        | mutmut threshold                         |
| **Performance**           | Benchmark/latency rule                   |
| **Stress / Load / Chaos** | NFR test applicability                   |

---

## 2. Inventário de componentes (Architecture v1.2)

| ID   | Componente                   | Container      | Path                                               | Estado    |
| ---- | ---------------------------- | -------------- | -------------------------------------------------- | --------- |
| C-01 | Shared Domain Kernel         | Shared         | `src/shared/domain/`                               | ✅        |
| C-02 | Shared DI Container          | Shared         | `src/shared/di/`                                   | ✅ legacy |
| C-03 | Shared Logging               | Shared         | `src/shared/infrastructure/logging/`               | ✅        |
| C-04 | Project Brain — Domain       | ATLAS          | `atlas/project_brain/domain/`                      | ✅        |
| C-05 | Project Brain — Application  | ATLAS          | `atlas/project_brain/application/`                 | ✅        |
| C-06 | Project Brain — Repositories | ATLAS          | `atlas/project_brain/infrastructure/repositories/` | ✅        |
| C-07 | Project Brain — Mapper       | ATLAS          | `infrastructure/mappers/`                          | ✅        |
| C-08 | Event Outbox & Publisher     | ATLAS          | `infrastructure/events/outbox_*`                   | 🎯 S3     |
| C-09 | Event Bus & Dispatcher       | ATLAS/Platform | `infrastructure/events/bus_*`                      | 🎯 S4     |
| C-10 | Event Serialization ACL      | ATLAS          | `infrastructure/events/acl_*`                      | 🎯 S3     |
| C-11 | ACL Event Handlers           | Cross-BC       | `*/infrastructure/acl/`                            | 🎯 S4     |
| C-12 | Project Brain — API          | Presentation   | `atlas/project_brain/api/`                         | ✅        |
| C-13 | Knowledge Model BC           | ATLAS          | `atlas/knowledge_model/`                           | 🎯 S8     |
| C-14 | Intent Engine BC             | ATLAS          | `atlas/intent_engine/`                             | 🎯 S9     |
| C-15 | Design Language BC           | ATLAS          | `atlas/design_language/`                           | 📋        |
| C-16 | Reasoning & Planning BC      | ATLAS          | `atlas/reasoning/`                                 | 📋        |
| C-17 | Studio Brain                 | Platform       | `platform/studio_brain/`                           | 📋        |
| C-18 | Workflow / Gatekeeper        | Platform       | `platform/workflow/`                               | 🎯 S13    |
| C-19 | Human Actors                 | Platform       | `platform/human_actors/`                           | 🎯 S6     |
| C-20 | Knowledge Repository         | Platform       | `platform/knowledge_repository/`                   | 📋        |
| C-21 | Office Memory                | Platform       | `platform/.../office_memory/`                      | 📋        |
| C-22 | Genome (7 domains)           | Platform       | `platform/genome/*/`                               | 📋        |
| C-23 | Design Critic Engine         | Engine         | `design_critic/`                                   | 🎯 S11    |
| C-24 | ORION Engine                 | Engine         | `orion/`                                           | 📋        |
| C-25 | NEXUS Engine                 | Engine         | `nexus/`                                           | 📋        |
| C-26 | LUMEN Engine                 | Engine         | `lumen/`                                           | 📋        |
| C-27 | AI Gateway — LLM             | AI Gateway     | `ai_gateway/llm/`                                  | 🎯 S7     |
| C-28 | AI Gateway — Embeddings      | AI Gateway     | `ai_gateway/embeddings/`                           | 🎯 S7     |
| C-29 | AI Gateway — Prompts         | AI Gateway     | `ai_gateway/prompts/`                              | 🎯 S7     |
| C-30 | AI Gateway — Router          | AI Gateway     | `ai_gateway/router/`                               | 🎯 S11    |
| C-31 | AI Gateway — Context Builder | AI Gateway     | `ai_gateway/context/`                              | 🎯 S9     |
| C-32 | AI Gateway — RAG Pipeline    | AI Gateway     | `ai_gateway/rag/`                                  | 🎯 S8     |
| C-33 | AI Gateway — Middleware      | AI Gateway     | `ai_gateway/middleware/`                           | 🎯 S7     |
| C-34 | Auth / JWT Presentation      | Presentation   | `api/auth/`                                        | 🎯 S5     |
| C-35 | Background Workers           | Infrastructure | `workers/`                                         | 🎯 S12    |
| C-36 | Message Broker Adapter       | Infrastructure | `infrastructure/messaging/`                        | 🎯 S12    |
| C-37 | Bootstrap / Composition Root | Bootstrap      | `src/bootstrap/`                                   | 🎯 S14    |
| C-38 | Architecture Compliance      | Repo           | `tests/architecture/`, import-linter               | 🎯 S14    |
| C-39 | Observability Middleware     | Cross-cutting  | `api/middleware/otel_*`                            | 🎯 S10    |
| C-40 | Alembic Migrations           | Infrastructure | `infrastructure/persistence/migrations/`           | ✅        |

---

## 3. Perfis por componente

### C-01 — Shared Domain Kernel

| Campo                                        | Especificação                                         |
| -------------------------------------------- | ----------------------------------------------------- |
| **Tipos obrigatórios**                       | Unit · Property · Architecture (no forbidden imports) |
| **Cobertura mín.**                           | **≥ 95%** lines · **≥ 90%** branches                  |
| **Framework**                                | pytest · Hypothesis                                   |
| **Ferramenta**                               | pytest · mutmut (domain subset)                       |
| **Quando executar**                          | Every PR                                              |
| **Pipeline**                                 | `make ci` → `pytest tests/unit/shared/domain/`        |
| **Critério aprovação**                       | 0 fail; coverage ≥ threshold; no import violations    |
| **Mutation Score**                           | **≥ 85%** (when active S14)                           |
| **Performance**                              | —                                                     |
| **Stress / Load / Chaos**                    | —                                                     |
| **Security**                                 | —                                                     |
| **AI / Prompt / Embeddings / RAG / Gateway** | —                                                     |
| **Observabilidade**                          | —                                                     |
| **Teste arquitetural**                       | **M** — shared must not import BCs                    |

---

### C-04 — Project Brain Domain

| Campo                     | Especificação                                               |
| ------------------------- | ----------------------------------------------------------- |
| **Tipos obrigatórios**    | Unit · Property · Contract (invariants) · Snapshot (events) |
| **Cobertura mín.**        | **≥ 95%** lines · **≥ 92%** branches                        |
| **Framework**             | pytest · Hypothesis                                         |
| **Ferramenta**            | pytest · syrupy (event payloads advisory S3)                |
| **Quando executar**       | Every PR touching `domain/`                                 |
| **Pipeline**              | `pytest tests/unit/atlas/project_brain/domain/`             |
| **Critério aprovação**    | All aggregate/VO/Guard tests pass; 0 framework imports      |
| **Mutation Score**        | **≥ 90%**                                                   |
| **Performance**           | —                                                           |
| **Stress / Load / Chaos** | —                                                           |
| **Security**              | AuthorshipGuard regression **M**                            |
| **Observabilidade**       | —                                                           |
| **Teste arquitetural**    | **M** domain isolation                                      |

**Subcomponentes:** ProjectBrain AR · Document · Decision · Task · Meeting · Constraint · BrandProfile · WorkflowState · AuthorshipGuard · WorkflowGatekeeper · 9 domain events

---

### C-05 — Project Brain Application

| Campo                  | Especificação                                        |
| ---------------------- | ---------------------------------------------------- |
| **Tipos obrigatórios** | Unit · Integration (mock ports) · Contract           |
| **Cobertura mín.**     | **≥ 90%** lines                                      |
| **Framework**          | pytest                                               |
| **Ferramenta**         | pytest · pytest-mock                                 |
| **Quando executar**    | Every PR                                             |
| **Pipeline**           | `pytest tests/unit/atlas/project_brain/application/` |
| **Critério aprovação** | 8 UCs happy + ≥1 error path each when touched        |
| **Mutation Score**     | **≥ 75%**                                            |
| **Performance**        | Benchmark UC hot path **A** S11                      |
| **Security**           | —                                                    |
| **Teste arquitetural** | **M** no infra imports                               |

---

### C-06 — Project Brain Repositories

| Campo                  | Especificação                                                    |
| ---------------------- | ---------------------------------------------------------------- |
| **Tipos obrigatórios** | Unit (mapper) · Integration · Contract · `@pytest.mark.postgres` |
| **Cobertura mín.**     | **≥ 85%** infrastructure repos                                   |
| **Framework**          | pytest                                                           |
| **Ferramenta**         | SQLAlchemy · Alembic · PostgreSQL CI service                     |
| **Quando executar**    | PR + postgres job                                                |
| **Pipeline**           | `pytest tests/.../test_*_repository*` · `pytest -m postgres`     |
| **Critério aprovação** | Port contract pass all adapters; migration up/down               |
| **Mutation Score**     | **≥ 65%** (advisory)                                             |
| **Performance**        | Query N+1 check **R** on PR                                      |
| **Stress**             | Connection pool **P** S12                                        |
| **Chaos**              | DB unavailable → readiness **P** S10                             |
| **Security**           | SQL injection **M** — parametrized only                          |
| **Teste arquitetural** | **M** infra → domain only                                        |

---

### C-08 — Event Outbox & Publisher

| Campo                  | Especificação                                              |
| ---------------------- | ---------------------------------------------------------- |
| **Tipos obrigatórios** | Unit · Integration · Contract · Snapshot/Golden (envelope) |
| **Cobertura mín.**     | **≥ 88%**                                                  |
| **Framework**          | pytest                                                     |
| **Ferramenta**         | PostgreSQL · SQLite · syrupy                               |
| **Quando executar**    | PR (S3+)                                                   |
| **Pipeline**           | `pytest tests/.../outbox*` · `-m postgres`                 |
| **Critério aprovação** | Same-TX save+outbox; no dispatch before commit             |
| **Mutation Score**     | **≥ 80%**                                                  |
| **Performance**        | Outbox insert p95 **A**                                    |
| **Load**               | Outbox backlog drain **P** S12                             |
| **Observabilidade**    | Outbox lag metric test **P** S11                           |
| **Teste arquitetural** | **M** ADR-0030 compliance                                  |

---

### C-09 — Event Bus & Dispatcher

| Campo                  | Especificação                                  |
| ---------------------- | ---------------------------------------------- |
| **Tipos obrigatórios** | Unit · Integration · E2E (UC→handler)          |
| **Cobertura mín.**     | **≥ 85%**                                      |
| **Framework**          | pytest                                         |
| **Ferramenta**         | InProcessEventBus test harness                 |
| **Quando executar**    | PR S4+                                         |
| **Pipeline**           | `pytest tests/integration/.../test_event_bus*` |
| **Critério aprovação** | 100% write UCs dispatch; idempotency pass      |
| **Mutation Score**     | **≥ 75%**                                      |
| **Performance**        | Sync handler ≤100ms **A**                      |
| **Stress**             | Handler failure storm **P** S12                |
| **Chaos**              | Kill worker → retry **P** S12                  |
| **Teste arquitetural** | **M** no domain import handlers                |

---

### C-10 — Event Serialization ACL

| Campo                  | Especificação                                              |
| ---------------------- | ---------------------------------------------------------- |
| **Tipos obrigatórios** | Unit · Snapshot · Golden Master                            |
| **Cobertura mín.**     | **100%** event types (9/9)                                 |
| **Framework**          | pytest · syrupy                                            |
| **Ferramenta**         | `@pytest.mark.parametrize` all catalog events              |
| **Quando executar**    | PR when ACL touched                                        |
| **Pipeline**           | `pytest tests/.../test_event_serialization_acl.py`         |
| **Critério aprovação** | All DOMAIN_EVENTS_CATALOG events serialize; wire v1 stable |
| **Mutation Score**     | **≥ 85%**                                                  |
| **Teste arquitetural** | **M**                                                      |

---

### C-11 — ACL Event Handlers

| Campo                  | Especificação                                           |
| ---------------------- | ------------------------------------------------------- |
| **Tipos obrigatórios** | Unit · Integration · Contract · Architecture            |
| **Cobertura mín.**     | **≥ 85%**                                               |
| **Framework**          | pytest                                                  |
| **Ferramenta**         | import-linter handler contracts                         |
| **Quando executar**    | PR S4+                                                  |
| **Pipeline**           | `pytest tests/.../acl/`                                 |
| **Critério aprovação** | Zero foreign domain entity imports; handler invoked E2E |
| **Mutation Score**     | **≥ 70%**                                               |
| **Teste arquitetural** | **M** ACL boundary                                      |

---

### C-12 — Project Brain API

| Campo                  | Especificação                                 |
| ---------------------- | --------------------------------------------- |
| **Tipos obrigatórios** | API · Integration · E2E · Security (auth S5+) |
| **Cobertura mín.**     | **≥ 90%** routers · **100%** endpoints        |
| **Framework**          | pytest · FastAPI TestClient                   |
| **Ferramenta**         | httpx · TestClient · schemathesis **A**       |
| **Quando executar**    | Every PR `api/`                               |
| **Pipeline**           | `pytest tests/.../api/`                       |
| **Critério aprovação** | Status codes + schema; auth matrix S5+        |
| **Mutation Score**     | **≥ 60%** (advisory)                          |
| **Performance**        | p95 read **<250ms** S11                       |
| **Load**               | k6 CRUD smoke **P** weekly S11                |
| **Stress**             | Spike 3× baseline **P** pre-release           |
| **Security**           | OWASP auth/IDOR **M** S5+                     |
| **Observabilidade**    | correlation_id in logs **M** S10              |

---

### C-13 — Knowledge Model BC

| Campo                  | Especificação                                   |
| ---------------------- | ----------------------------------------------- |
| **Tipos obrigatórios** | Unit · Integration · E2E ingest · AI mock · RAG |
| **Cobertura mín.**     | Domain **≥ 95%** · Infra **≥ 80%**              |
| **Framework**          | pytest                                          |
| **Ferramenta**         | mock LLM · PgVector test container **P**        |
| **Quando executar**    | PR S8+                                          |
| **Pipeline**           | `pytest tests/unit/atlas/knowledge_model/`      |
| **Critério aprovação** | RegisterDoc→extract→KnowledgeItemAdded E2E      |
| **Mutation Score**     | **≥ 80%** domain                                |
| **Performance**        | Extract async 202 **M** — never block HTTP >60s |
| **AI / Gateway**       | **M** via ai_gateway mock                       |
| **Embeddings**         | **M** round-trip mock S8                        |
| **RAG**                | Nightly precision@k **M** S8                    |
| **Prompt**             | Extraction prompt fixtures **M**                |
| **Teste arquitetural** | **M**                                           |

---

### C-14 — Intent Engine BC

| Campo                  | Especificação                                    |
| ---------------------- | ------------------------------------------------ |
| **Tipos obrigatórios** | Unit · Integration · E2E intent flow · AI Safety |
| **Cobertura mín.**     | **≥ 85%**                                        |
| **Framework**          | pytest                                           |
| **Ferramenta**         | ai_gateway mock · human-confirm flow tests       |
| **Quando executar**    | PR S9+                                           |
| **Pipeline**           | `pytest tests/.../intent_engine/`                |
| **Critério aprovação** | DeclareIntent→decompose→confirm; AuthorshipGuard |
| **Mutation Score**     | **≥ 75%**                                        |
| **AI / Prompt**        | Decompose prompts **M**                          |
| **RAG**                | Context builder integration **M**                |
| **Gateway**            | **M**                                            |
| **Teste arquitetural** | **M**                                            |

---

### C-27 — AI Gateway LLM

| Campo                  | Especificação                                            |
| ---------------------- | -------------------------------------------------------- |
| **Tipos obrigatórios** | Unit · Integration (mock HTTP) · Contract · AI · Gateway |
| **Cobertura mín.**     | **≥ 85%**                                                |
| **Framework**          | pytest · pytest-httpx                                    |
| **Ferramenta**         | respx/httpx mock · optional sandbox nightly              |
| **Quando executar**    | PR S7+ · nightly sandbox                                 |
| **Pipeline**           | `pytest tests/ai/gateway/`                               |
| **Critério aprovação** | 0 OpenAI SDK outside gateway; timeout/retry covered      |
| **Mutation Score**     | **≥ 70%**                                                |
| **Performance**        | Timeout enforced **M**                                   |
| **Security**           | No key in logs **M**                                     |
| **Prompt Injection**   | Indirect via prompts **M**                               |
| **Observabilidade**    | Token/cost spans **M** S11                               |
| **Teste arquitetural** | **M** import-linter ai_gateway isolation                 |

---

### C-28 — AI Gateway Embeddings

| Campo                  | Especificação                              |
| ---------------------- | ------------------------------------------ |
| **Tipos obrigatórios** | Unit · Integration · Contract · Embeddings |
| **Cobertura mín.**     | **≥ 85%**                                  |
| **Framework**          | pytest                                     |
| **Ferramenta**         | mock embedding vectors · dimension assert  |
| **Quando executar**    | PR S7+                                     |
| **Pipeline**           | `pytest tests/ai/embeddings/`              |
| **Critério aprovação** | Stable dimensions; batch/ single path      |
| **Mutation Score**     | **≥ 70%**                                  |
| **Performance**        | Batch embed benchmark **A**                |
| **RAG**                | Downstream chunk embed **M** S8            |

---

### C-29 — AI Gateway Prompts

| Campo                  | Especificação                                        |
| ---------------------- | ---------------------------------------------------- |
| **Tipos obrigatórios** | Prompt · Snapshot · AI Safety · Unit                 |
| **Cobertura mín.**     | **100%** versioned prompts                           |
| **Framework**          | pytest                                               |
| **Ferramenta**         | YAML fixtures · template hash · deepeval **A**       |
| **Quando executar**    | PR prompts/ · nightly eval                           |
| **Pipeline**           | `pytest tests/ai/prompts/`                           |
| **Critério aprovação** | Variables injected; guardrails present; schema valid |
| **Mutation Score**     | N/A (templates)                                      |
| **Prompt Injection**   | **M** — injection battery pass                       |
| **AI Safety**          | Constitution strings **M**                           |

---

### C-32 — AI Gateway RAG Pipeline

| Campo                  | Especificação                                |
| ---------------------- | -------------------------------------------- |
| **Tipos obrigatórios** | Unit · RAG eval · Integration · Golden       |
| **Cobertura mín.**     | Pipeline **≥ 80%** · eval dataset fixed      |
| **Framework**          | pytest · ragas **A**                         |
| **Ferramenta**         | `tests/rag/fixtures/corpus/`                 |
| **Quando executar**    | Nightly · PR retrieval changes               |
| **Pipeline**           | `pytest tests/rag/` · nightly `rag-eval` job |
| **Critério aprovação** | precision@k ≥ threshold; citations present   |
| **Mutation Score**     | **≥ 65%** chunker                            |
| **Performance**        | Retrieval p95 **A**                          |
| **Embeddings**         | **M**                                        |
| **Prompt**             | RAG prompt templates **M**                   |

---

### C-34 — Auth / JWT Presentation

| Campo                  | Especificação                        |
| ---------------------- | ------------------------------------ |
| **Tipos obrigatórios** | Integration · API · Security · OWASP |
| **Cobertura mín.**     | **≥ 90%** auth module                |
| **Framework**          | pytest                               |
| **Ferramenta**         | JWT test fixtures · bandit           |
| **Quando executar**    | PR S5+                               |
| **Pipeline**           | `pytest tests/.../test_auth*`        |
| **Critério aprovação** | 401/403/200 matrix; domain auth-free |
| **Mutation Score**     | **≥ 75%**                            |
| **Security**           | **M**                                |
| **OWASP**              | A07 broken auth **M**                |

---

### C-35 — Background Workers

| Campo                  | Especificação                          |
| ---------------------- | -------------------------------------- |
| **Tipos obrigatórios** | Integration · Chaos · Load             |
| **Cobertura mín.**     | **≥ 80%**                              |
| **Framework**          | pytest                                 |
| **Ferramenta**         | docker-compose · broker test container |
| **Quando executar**    | PR S12+ · nightly chaos                |
| **Pipeline**           | `pytest tests/integration/workers/`    |
| **Critério aprovação** | Job survives restart; DLQ on failure   |
| **Mutation Score**     | **≥ 65%**                              |
| **Performance**        | Lag p95 <5s staging **M**              |
| **Stress**             | Worker kill retry **M**                |
| **Chaos**              | **M** broker partition drill           |
| **Load**               | Ingestion throughput **A**             |

---

### C-38 — Architecture Compliance

| Campo                  | Especificação                                 |
| ---------------------- | --------------------------------------------- |
| **Tipos obrigatórios** | Architecture · Contract (import-linter)       |
| **Cobertura mín.**     | **100%** contracts · **100%** forbidden paths |
| **Framework**          | pytest · import-linter                        |
| **Ferramenta**         | `make architecture` · `check_architecture.py` |
| **Quando executar**    | Every PR S14+                                 |
| **Pipeline**           | `make ci` (architecture step)                 |
| **Critério aprovação** | 0 layer violations; 0 forbidden folders       |
| **Mutation Score**     | —                                             |
| **Teste arquitetural** | **M** meta-gate                               |

---

### C-39 — Observability Middleware

| Campo                  | Especificação                                            |
| ---------------------- | -------------------------------------------------------- |
| **Tipos obrigatórios** | Observabilidade · Integration · Logs · Tracing · Metrics |
| **Cobertura mín.**     | **≥ 80%** middleware                                     |
| **Framework**          | pytest · OTel test exporter                              |
| **Ferramenta**         | caplog · OTel in-memory exporter                         |
| **Quando executar**    | PR S10+                                                  |
| **Pipeline**           | `pytest tests/observability/`                            |
| **Critério aprovação** | correlation_id 100%; trace ≥95% S11; no PII logs         |
| **Mutation Score**     | **≥ 60%**                                                |
| **Performance**        | OTel overhead <10% **A**                                 |

---

### C-40 — Alembic Migrations

| Campo                  | Especificação                                  |
| ---------------------- | ---------------------------------------------- |
| **Tipos obrigatórios** | Integration · `@pytest.mark.postgres`          |
| **Cobertura mín.**     | **100%** revisions tested up/down              |
| **Framework**          | pytest                                         |
| **Ferramenta**         | Alembic · temp DB                              |
| **Quando executar**    | PR migration files                             |
| **Pipeline**           | `pytest tests/integration/.../test_migration*` |
| **Critério aprovação** | upgrade head + downgrade -1 pass               |
| **Chaos**              | Failed migration rollback **R**                |

---

### Componentes scaffold (C-15–C-26, C-17, C-20–C-22, C-24–C-26)

Quando implementados, **herdam o perfil do BC reference** (C-04/C-05/C-06/C-12):

| Perfil               | Valor padrão scaffold→prod            |
| -------------------- | ------------------------------------- |
| Domain coverage      | ≥ 95%                                 |
| Application coverage | ≥ 90%                                 |
| Infra coverage       | ≥ 80%                                 |
| API endpoints        | 100% auth+contract                    |
| Mutation domain      | ≥ 80%                                 |
| Architecture         | **M**                                 |
| AI components        | Gateway mock **M**                    |
| E2E                  | 1 journey minimum at BC first release |

---

## 4. Matriz Componente × Tipo de Teste

**Legenda:** **M** = Mandatory · **A** = Advisory · **P** = Planned · **—** = N/A

| Componente             | Unit | Integ | Contract | API | Arch | Prop | Mut | Snap | Gold | E2E | Perf | Load | Stress | Chaos | Sec | OWASP | AI  | Prompt | Emb | RAG | GW  | Obs |
| ---------------------- | ---- | ----- | -------- | --- | ---- | ---- | --- | ---- | ---- | --- | ---- | ---- | ------ | ----- | --- | ----- | --- | ------ | --- | --- | --- | --- |
| C-01 Shared Domain     | M    | —     | —        | —   | M    | M    | M   | —    | —    | —   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-02 Shared DI         | M    | M     | —        | —   | M    | —    | A   | —    | —    | —   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-03 Shared Logging    | M    | M     | —        | —   | —    | —    | A   | —    | —    | —   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | M   |
| C-04 PB Domain         | M    | —     | M        | —   | M    | M    | M   | M    | —    | —   | —    | —    | —      | —     | M   | —     | —   | —      | —   | —   | —   | —   |
| C-05 PB Application    | M    | M     | M        | —   | M    | —    | M   | —    | —    | —   | A    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-06 PB Repositories   | M    | M     | M        | —   | M    | —    | A   | —    | —    | —   | M    | —    | —      | P     | M   | —     | —   | —      | —   | —   | —   | —   |
| C-07 PB Mapper         | M    | M     | —        | —   | —    | —    | A   | —    | —    | —   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-08 Outbox            | M    | M     | M        | —   | M    | —    | M   | M    | M    | —   | A    | P    | —      | —     | —   | —     | —   | —      | —   | —   | —   | P   |
| C-09 Event Bus         | M    | M     | M        | —   | M    | —    | M   | —    | —    | M   | A    | —    | P      | P     | —   | —     | —   | —      | —   | —   | —   | P   |
| C-10 Event ACL         | M    | M     | M        | —   | M    | M    | M   | M    | M    | —   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-11 ACL Handlers      | M    | M     | M        | —   | M    | —    | M   | —    | —    | M   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-12 PB API            | M    | M     | —        | M   | M    | —    | A   | —    | —    | M   | M    | P    | P      | —     | M   | M     | —   | —      | —   | —   | —   | M   |
| C-13 Knowledge Model   | M    | M     | M        | M   | M    | M    | M   | —    | —    | M   | M    | —    | —      | —     | —   | —     | M   | M      | M   | M   | M   | M   |
| C-14 Intent Engine     | M    | M     | M        | M   | M    | —    | M   | —    | —    | M   | A    | —    | —      | —     | —   | —     | M   | M      | —   | M   | M   | M   |
| C-15–16 ATLAS scaffold | M    | M     | M        | P   | M    | M    | P   | —    | —    | P   | A    | —    | —      | —     | —   | —     | P   | P      | P   | P   | P   | P   |
| C-17–22 Platform       | M    | M     | M        | P   | M    | M    | P   | —    | —    | P   | A    | —    | —      | —     | P   | P     | —   | —      | —   | —   | —   | P   |
| C-18 Workflow          | M    | M     | M        | M   | M    | —    | M   | —    | —    | M   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-19 Human Actors      | M    | M     | M        | —   | M    | —    | M   | —    | —    | M   | —    | —    | —      | —     | M   | M     | —   | —      | —   | —   | —   | —   |
| C-23 Design Critic     | M    | M     | M        | P   | M    | —    | P   | —    | —    | P   | A    | —    | —      | —     | —   | —     | M   | M      | —   | —   | M   | M   |
| C-24–26 Engines        | M    | M     | M        | P   | M    | —    | P   | —    | —    | P   | A    | P    | P      | P     | —   | —     | P   | —      | —   | —   | —   | P   |
| C-27 LLM Gateway       | M    | M     | M        | —   | M    | —    | M   | —    | —    | —   | M    | —    | —      | —     | M   | —     | M   | M      | —   | —   | M   | M   |
| C-28 Embeddings        | M    | M     | M        | —   | M    | —    | M   | —    | —    | —   | A    | —    | —      | —     | —   | —     | M   | —      | M   | M   | M   | —   |
| C-29 Prompts           | M    | —     | —        | —   | —    | —    | —   | M    | M    | —   | —    | —    | —      | —     | M   | —     | M   | M      | —   | M   | M   | —   |
| C-30 Router/Fallback   | M    | M     | M        | —   | M    | —    | M   | —    | —    | M   | M    | —    | P      | P     | —   | —     | M   | —      | —   | —   | M   | M   |
| C-31 Context Builder   | M    | M     | M        | —   | M    | —    | M   | —    | M    | M   | A    | —    | —      | —     | M   | —     | M   | M      | M   | M   | M   | —   |
| C-32 RAG Pipeline      | M    | M     | M        | —   | M    | —    | M   | M    | M    | M   | M    | A    | —      | —     | M   | —     | M   | M      | M   | M   | M   | —   |
| C-33 GW Middleware     | M    | M     | —        | —   | M    | —    | A   | —    | —    | —   | M    | —    | —      | —     | M   | —     | M   | —      | —   | —   | M   | M   |
| C-34 Auth JWT          | M    | M     | —        | M   | M    | —    | M   | —    | —    | M   | —    | —    | —      | —     | M   | M     | —   | —      | —   | —   | —   | M   |
| C-35 Workers           | M    | M     | M        | —   | M    | —    | M   | —    | —    | M   | M    | M    | M      | M     | —   | —     | —   | —      | —   | —   | —   | M   |
| C-36 Broker            | M    | M     | M        | —   | M    | —    | A   | —    | —    | M   | M    | M    | M      | M     | —   | —     | —   | —      | —   | —   | —   | M   |
| C-37 Bootstrap         | M    | M     | M        | —   | M    | —    | A   | —    | —    | M   | —    | —    | —      | —     | M   | —     | —   | —      | —   | —   | —   | —   |
| C-38 Arch Compliance   | —    | M     | M        | —   | M    | —    | —   | —    | —    | —   | —    | —    | —      | —     | —   | —     | —   | —      | —   | —   | —   | —   |
| C-39 Observability     | M    | M     | —        | M   | —    | —    | A   | —    | —    | M   | M    | —    | —      | —     | M   | —     | —   | —      | —   | —   | —   | M   |
| C-40 Migrations        | —    | M     | —        | —   | —    | —    | —   | —    | —    | —   | —    | —    | —      | P     | —   | —     | —   | —      | —   | —   | —   | —   |

---

## 5. Matriz Componente × Pipeline

| Componente         | PR Fast (`make ci`) | PR Postgres | Nightly     | Weekly Load | Pre-Release    | Release |
| ------------------ | ------------------- | ----------- | ----------- | ----------- | -------------- | ------- |
| C-01–07 PB core    | M                   | M (repos)   | Mut         | —           | Regress        | M       |
| C-08–11 Events     | M                   | M           | Mut         | —           | E2E            | M       |
| C-12 API           | M                   | M           | —           | k6 smoke    | E2E+Load       | M       |
| C-13–14 Cognition  | M                   | M           | RAG+AI eval | —           | E2E            | M       |
| C-27–33 AI Gateway | M                   | —           | Prompt+AI   | —           | Fallback drill | M       |
| C-34 Auth          | M                   | M           | bandit      | —           | OWASP          | M       |
| C-35–36 Workers    | M                   | M           | Chaos       | Load        | Stress         | M       |
| C-38 Architecture  | M (S14+)            | —           | —           | —           | Arch audit     | M       |
| C-39 Observability | M (S10+)            | M           | Trace audit | —           | Staging        | M       |

---

## 6. Critérios globais de aprovação

| Gate                | Critério                                                 |
| ------------------- | -------------------------------------------------------- |
| **PR Merge**        | All **M** cells for touched components green             |
| **Sprint Close**    | All implemented components in sprint scope meet coverage |
| **Release Tag**     | Full row **M** for release scope + E2E + load baseline   |
| **Production v2.0** | Entire matrix **M** active for C-01–C-40 implemented     |

### Mutation Score — programa

| Camada              | S14+ target      |
| ------------------- | ---------------- |
| `shared/domain/`    | ≥ 85%            |
| `*/domain/`         | ≥ 80–90%         |
| `*/application/`    | ≥ 70–75%         |
| `*/infrastructure/` | ≥ 65% (advisory) |
| `ai_gateway/`       | ≥ 70%            |

### Performance / Load / Stress / Chaos — programa

| Test            | Tool                    | When            | Pass criteria                           |
| --------------- | ----------------------- | --------------- | --------------------------------------- |
| **Performance** | pytest-benchmark        | Nightly S11+    | ≤20% regression vs baseline             |
| **Load**        | k6                      | Weekly S11+     | 600 req/min target S15; p95 <250ms read |
| **Stress**      | k6 stress executor      | Pre-release S15 | Graceful degradation; no OOM            |
| **Chaos**       | toxiproxy / kill worker | Nightly S12+    | Recovery <60s; DLQ captures             |

---

## 7. Comandos por pipeline

```bash
# PR Fast
make ci
pytest tests/unit/ tests/integration/ -m "not postgres and not slow"

# PR Postgres
pytest -m postgres

# Nightly
pytest -m "slow or ai or rag" --cov=src
mutmut run
bandit -r src/
pytest tests/performance/ --benchmark-only

# Weekly
k6 run tests/load/baseline.js

# Pre-release
pytest tests/e2e/ -m e2e
pytest tests/load/stress/
```

---

## 8. Referências

| Documento                                                            | Relação             |
| -------------------------------------------------------------------- | ------------------- |
| [TESTING_STRATEGY.md](TESTING_STRATEGY.md)                           | Taxonomia 18 tipos  |
| [QUALITY_GATES_REGISTRY.md](../governance/QUALITY_GATES_REGISTRY.md) | QG-07, QG-08, QG-09 |
| [c4/04-code-organization.md](../c4/04-code-organization.md)          | Component map       |
| [sprints/factory/](../sprints/factory/)                              | Sprint test targets |

---

## 9. Document History

| Version | Date       | Changes                                                    |
| ------- | ---------- | ---------------------------------------------------------- |
| 1.0     | 2026-07-23 | Matriz definitiva — 40 componentes · Component×Test matrix |
