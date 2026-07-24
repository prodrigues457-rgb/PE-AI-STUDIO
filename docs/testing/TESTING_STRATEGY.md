# PE AI Studio — Estratégia de Testes

## Document Metadata

| Field                      | Value                                                      |
| -------------------------- | ---------------------------------------------------------- |
| **Version**                | 1.0                                                        |
| **Status**                 | Active                                                     |
| **Architecture Version**   | 1.0                                                        |
| **Implementation Version** | Sprint 2 (baseline) → Phase 7 (production)                 |
| **Related ADRs**           | ADR-0001, ADR-0013, ADR-0014, ADR-0023, ADR-0027, ADR-0030 |
| **Owner**                  | Test Architect / Chief architect                           |
| **Last Reviewed**          | 2026-07-23                                                 |
| **Audience**               | Engenheiros, QA, reviewers, DevOps                         |

**Autoridade:** Documento oficial da estratégia de testes do PE AI Studio. Complementa [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) (ENG07 — test types · matrix), [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) (ENG11 — performance tests · budgets), [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) (ENG12 — test scaffolds · make test), [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) (IMP01 — core-sdk contract tests), [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) (IMP02 — runtime lifecycle tests), [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP03 — memory consistency tests), [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP04 — inference · graph tests), [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP05 — classification · resolution tests), [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP06 — composition · validation tests), [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP07 — planning · optimization tests), [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP08 — execution · recovery tests), [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP09 — coordination · load tests), [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP10 — security · invoke tests), [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP11 — recovery · lifecycle tests), [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP12 — flow · history tests), [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) (IMP13 — interaction · accessibility tests), [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md) (ENG10 — observability tests), [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md) (ENG09 — security tests · sandbox), [Release Engineering Architecture](../engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) (ENG08 — release-tier tests), [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) (ENG06 — gates · reports), [Runtime Architecture](../development/RUNTIME_ARCHITECTURE.md) §12 (Runtime tests), [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) §12 (Core SDK tests), [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) §12 (test layout), [TEST_MATRIX.md](TEST_MATRIX.md) (matriz definitiva Componente×Teste), [ARCHITECTURE_QUALITY_GATES](../ARCHITECTURE_QUALITY_GATES.md), [CODE_REVIEW_PROCESS](../governance/CODE_REVIEW_PROCESS.md) e [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md).

**Baseline actual:** pytest 8.x · 173 testes · `make ci` · import-linter · coverage advisory (`fail_under = 0`)

---

## 1. Princípios

1. **Knowledge before geometry** — testes validam regras de domínio e rastreabilidade antes de detalhes de infra.
2. **Pirâmide invertida controlada** — maioria unit; integração focada; E2E/load mínimos mas significativos.
3. **Ports testáveis** — domain/application testados sem DB, HTTP ou LLM real.
4. **Arquitectura é testável** — boundaries enforced por import-linter + architecture tests.
5. **Fail fast no CI** — gates bloqueantes antes de merge; suites pesadas em nightly/release.
6. **Sem flakiness aceite** — testes instáveis são bugs de teste, não ruído.

---

## 2. Pirâmide e Taxonomia

```mermaid
flowchart TB
    subgraph ci [Every PR — make ci]
        UNIT[Unit Tests]
        ARCH[Architecture Tests]
        INT[Integration Tests — SQLite/InMemory]
        API[API Tests — TestClient]
        CONTRACT[Contract Tests — ports]
    end
    subgraph pr_plus [PR + postgres service]
        INT_PG[Integration — PostgreSQL]
    end
    subgraph nightly [Nightly / pre-release]
        MUT[Mutation Tests]
        PROP[Property Tests]
        PERF[Performance Tests]
        LOAD[Load / Stress]
        SEC[Security Scan]
        AI[AI / Prompt / RAG]
        OBS[Observability Tests]
    end
    subgraph release [Release gate]
        E2E[E2E]
        GOLD[Golden Master]
        SNAP[Snapshot Tests]
    end
    ci --> pr_plus --> nightly --> release
```

| #   | Tipo                | Tier CI              | Estado actual | Target phase   |
| --- | ------------------- | -------------------- | ------------- | -------------- |
| 1   | Unit Tests          | PR blocking          | **Active**    | Sprint 2       |
| 2   | Integration Tests   | PR blocking          | **Active**    | Sprint 2       |
| 3   | Architecture Tests  | PR blocking          | Planned       | MIP Sprint 14  |
| 4   | Mutation Tests      | Nightly advisory     | Planned       | MIP Sprint 14+ |
| 5   | Property Tests      | PR (domain)          | Planned       | Sprint 3+      |
| 6   | Contract Tests      | PR blocking          | **Partial**   | Sprint 3       |
| 7   | API Tests           | PR blocking          | **Active**    | Sprint 2       |
| 8   | Performance Tests   | Nightly              | Planned       | MIP Sprint 11  |
| 9   | Load Tests          | Weekly / pre-release | Planned       | MIP Sprint 11  |
| 10  | Stress Tests        | Pre-release          | Planned       | MIP Sprint 15  |
| 11  | Snapshot Tests      | PR (serializers)     | Planned       | Sprint 3       |
| 12  | Golden Master       | Release              | Planned       | Sprint 4+      |
| 13  | End-to-End          | Staging / release    | **Partial**   | Sprint 5+      |
| 14  | Security Tests      | PR + nightly         | **Partial**   | Sprint 3       |
| 15  | AI Tests            | PR (gateway)         | Planned       | MIP Sprint 7   |
| 16  | Prompt Tests        | PR + nightly         | Planned       | MIP Sprint 7   |
| 17  | RAG Tests           | Nightly              | Planned       | MIP Sprint 8   |
| 18  | Observability Tests | PR + staging         | Planned       | MIP Sprint 11  |

---

## 3. Estrutura de Pastas (target)

```
tests/
├── conftest.py                 # fixtures globais, markers
├── unit/                       # fast, isolated, no I/O
│   ├── shared/domain/
│   └── atlas/project_brain/
│       ├── domain/
│       ├── application/
│       ├── infrastructure/   # mappers, pure adapters com mocks
│       └── api/
├── integration/                # adapters reais, DB, HTTP stack
│   └── atlas/project_brain/
├── architecture/               # ADR-0023 — scaffold, forbidden paths
│   ├── _paths.py
│   ├── test_layers.py
│   ├── test_imports.py
│   └── test_dependencies.py
├── contract/                   # port contracts, event schemas, OpenAPI
│   └── atlas/project_brain/
├── api/                        # HTTP contract + status codes (opcional split)
├── e2e/                        # full environment, staging
├── performance/                # pytest-benchmark
├── security/                   # auth, injection, secrets
├── ai/                         # gateway mocks, prompt fixtures
├── rag/                        # retrieval quality
├── observability/              # logs, metrics, traces
├── golden/                     # golden master fixtures
├── snapshots/                  # syrupy / json snapshots
└── rhino/                      # Rhino plugin subsystems (DEV04–06)
    ├── observers/              # canonical event translation — DEV05
    ├── command-engine/         # transaction, executor, rollback — DEV06
    └── context-sync/           # snapshot, delta, entity graph — DEV07
└── grasshopper/                # GH platform subsystems — DEV08
    ├── definition/             # parser → GDM — DEV09
    ├── generation/             # intent → GDM + PSG — DEV17
    ├── analysis/               # GDM + PSG → reports — DEV18
    ├── debug/                  # failure → repair plan — DEV19
    ├── pcm/                    # native → PCM — DEV13
    ├── observers/              # canvas events → canonical — DEV14
    ├── context-sync/           # parametric context model — DEV15
    ├── psg/                    # GDM → PSG interpreters — DEV10
    ├── lifecycle/              # state machine — DEV11
    ├── execution/              # graph execution — DEV12
    └── command-engine/         # canvas mutations — DEV16
```

**Rhino subsystem tests:** See DEV05–DEV07 architecture docs §12.

**Grasshopper subsystem tests:** See DEV08–DEV19 architecture docs §12 — DEV08R through DEV19R compliance.

**Intent Orchestration tests:** See [Intent Orchestration Architecture](docs/development/INTENT_ORCHESTRATION_ARCHITECTURE.md) §12 — DEV20R compliance — `tests/core-sdk/intent-orchestration/`.

**Planning tests:** See [Planning Architecture](docs/development/PLANNING_ARCHITECTURE.md) §12 — DEV21R compliance — `tests/core-sdk/planning/`.

**Task Execution tests:** See [Task Execution Architecture](docs/development/TASK_EXECUTION_ARCHITECTURE.md) §12 — DEV22R compliance — `tests/runtime/task-execution/`.

**Agent Coordination tests:** See [Agent Coordination Architecture](docs/development/AGENT_COORDINATION_ARCHITECTURE.md) §12 — DEV23R compliance — `tests/core-sdk/agent-coordination/`.

**Tool Invocation tests:** See [Tool Invocation Architecture](docs/development/TOOL_INVOCATION_ARCHITECTURE.md) §12 — DEV24R compliance — `tests/core-sdk/tool-invocation/`.

**Multi-Agent Collaboration tests:** See [Multi-Agent Collaboration Architecture](docs/development/MULTI_AGENT_COLLABORATION_ARCHITECTURE.md) §12 — DEV25R compliance — `tests/core-sdk/multi-agent-collaboration/`.

**Workflow tests:** See [Workflow Architecture](docs/development/WORKFLOW_ARCHITECTURE.md) §12 — DEV26R compliance — `tests/workflow/`.

**Session tests:** See [Session Architecture](docs/development/SESSION_ARCHITECTURE.md) §12 — DEV27R compliance — `tests/runtime/session/`.

**Conversation tests:** See [Conversation Architecture](docs/development/CONVERSATION_ARCHITECTURE.md) §12 — DEV28R compliance — `tests/core-sdk/conversation/`.

**Human Interaction tests:** See [Human Interaction Architecture](docs/development/HUMAN_INTERACTION_ARCHITECTURE.md) §12 — DEV29R compliance — `tests/core-sdk/human-interaction/`.

**Architecture Baseline tests:** See [Architecture Baseline & Governance](docs/development/ARCHITECTURE_BASELINE_GOVERNANCE.md) §13 — DEV30R compliance — `tests/governance/architecture-baseline/`.

**Architecture Release 1.0:** See [Architecture Release](releases/v1.0/ARCHITECTURE_RELEASE.md) — AR01 — 36 normative documents · Stable.

**Markers pytest (registo em `pyproject.toml`):**

| Marker         | Uso                                |
| -------------- | ---------------------------------- |
| `postgres`     | Requer PostgreSQL (`DATABASE_URL`) |
| `slow`         | Excluído do CI rápido; nightly     |
| `integration`  | I/O real (DB, HTTP externo)        |
| `architecture` | ADR-0023 suite                     |
| `contract`     | Port / schema contracts            |
| `e2e`          | Ambiente completo                  |
| `ai`           | Chamadas LLM (mock ou sandbox key) |
| `rag`          | Pipeline retrieval                 |
| `security`     | Testes de segurança activos        |

---

## 4. Pipeline Matrix

| Pipeline          | Trigger                                           | Suites                                                                          | Timeout target |
| ----------------- | ------------------------------------------------- | ------------------------------------------------------------------------------- | -------------- |
| **PR — Fast**     | Every PR                                          | lint, mypy, unit, integration (in-memory/SQLite), import-lint, api (TestClient) | < 8 min        |
| **PR — Postgres** | PR com label `postgres` ou path `infrastructure/` | `pytest -m postgres`                                                            | < 12 min       |
| **PR — Docs**     | PR `docs/`                                        | `make docs-check`                                                               | < 2 min        |
| **Nightly**       | cron 02:00 UTC                                    | mutation (advisory), property, perf smoke, security scan, ai/rag mocks          | < 45 min       |
| **Weekly Load**   | domingo                                           | k6/Locust baseline ATAM                                                         | < 30 min       |
| **Pre-release**   | tag RC                                            | E2E staging, golden master, stress, full security                               | < 90 min       |
| **Release**       | tag `v*`                                          | all green + manual sign-off                                                     | —              |

**Comandos Makefile (target):**

```bash
make test              # unit + integration (default, no postgres)
make test-postgres     # pytest -m postgres
make test-arch         # pytest tests/architecture/ (ADR-0023)
make test-contract     # pytest -m contract
make test-api          # pytest tests/integration/ tests/api/
make test-cov          # pytest --cov=src --cov-report=term-missing
make test-mutation     # mutmut run (nightly)
make test-property     # pytest tests/ -m property (hypothesis)
make test-security     # bandit + pip-audit + pytest tests/security/
make test-ai           # pytest tests/ai/ -m ai
make test-e2e          # pytest tests/e2e/ -m e2e
make ci                # lint + typecheck + test + import-lint (+ arch when active)
```

---

## 5. Cobertura — Política por Camada

| Camada              | Mínimo actual    | Target Sprint 3 | Target Production |
| ------------------- | ---------------- | --------------- | ----------------- |
| `domain/`           | Advisory         | **≥ 95%** lines | **≥ 95%**         |
| `application/`      | Advisory         | **≥ 90%**       | **≥ 90%**         |
| `infrastructure/`   | Advisory         | **≥ 80%**       | **≥ 85%**         |
| `api/`              | Advisory         | **≥ 85%**       | **≥ 90%**         |
| **Global `src/`**   | 0 (`fail_under`) | **≥ 80%**       | **≥ 85%**         |
| **Branch coverage** | Advisory         | domain ≥ 90%    | domain ≥ 92%      |

Promoção incremental de `fail_under` no `pyproject.toml` — ver MIP Sprint 14 T14.6.

---

## 6. Tipos de Teste — Especificação Completa

---

### 6.1 Unit Tests

| Campo                  | Definição                                                                                                                                                                                                      |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar regras de negócio, VOs, agregados, use cases e serviços de aplicação **isolados** — sem DB, HTTP ou LLM. Garantir regressão rápida e documentação viva do domínio.                                     |
| **Framework**          | pytest 8.x                                                                                                                                                                                                     |
| **Ferramenta**         | pytest · pytest-mock (opcional) · fixtures em `conftest.py`                                                                                                                                                    |
| **Cobertura mínima**   | Domain **≥ 95%** (target); application **≥ 90%**; cada use case novo com happy + error path                                                                                                                    |
| **Quando executar**    | Every commit local; **every PR** (blocking); pre-push hook (recomendado)                                                                                                                                       |
| **Pipeline**           | `make test` → `pytest tests/unit/` · job CI `Pytest`                                                                                                                                                           |
| **Boas práticas**      | Arrange-Act-Assert; um comportamento por teste; nomes descrevem regra (`test_create_project_raises_when_name_empty`); mocks só para ports; VOs testados sem mocks; `@pytest.mark.parametrize` para invariantes |
| **Anti-patterns**      | Testar implementation detail; mock excessivo do SUT; imports SQLAlchemy/FastAPI em `tests/unit/domain/`; testes que dependem de ordem; sleep/time flaky; assert genérico sem mensagem                          |
| **Definition of Done** | [ ] Testes unitários para todo código novo em domain/application [ ] Happy + ≥1 error path [ ] `make ci` verde [ ] Sem I/O real [ ] Reviewer confirma regra de negócio coberta                                 |

**Localização:** `tests/unit/{bc}/{layer}/`

---

### 6.2 Integration Tests

| Campo                  | Definição                                                                                                                                                             |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar adapters (repositories, outbox, UoW, mappers) com persistência real ou in-memory fiel; verificar transações, migrations e wiring DI.                          |
| **Framework**          | pytest 8.x                                                                                                                                                            |
| **Ferramenta**         | SQLAlchemy + SQLite (default) · PostgreSQL (`@pytest.mark.postgres`) · Alembic migrations · fixtures `container`                                                      |
| **Cobertura mínima**   | Cada adapter SQL novo: ≥1 teste integração; outbox/UoW: transação commit/rollback cobertos                                                                            |
| **Quando executar**    | Every PR (SQLite/InMemory); PR com infra PG: `pytest -m postgres`; local antes de merge em adapters                                                                   |
| **Pipeline**           | `pytest tests/integration/` · CI step `pytest -m postgres` (Sprint 3+)                                                                                                |
| **Boas práticas**      | DB isolada por teste (transaction rollback ou tmp file); migrations aplicadas no fixture; testar mapper round-trip; port contract reutilizado                         |
| **Anti-patterns**      | Partilhar DB state entre testes; depender de ordem; PostgreSQL skip silencioso sem marker; testar domain rules aqui (duplicar unit)                                   |
| **Definition of Done** | [ ] Adapter coberto com persistência real [ ] Migration testada se schema novo [ ] `@pytest.mark.postgres` se PG-specific [ ] Rollback/cleanup garantido [ ] CI verde |

**Localização:** `tests/integration/{bc}/`

---

### 6.3 Architecture Tests

| Campo                  | Definição                                                                                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Enforce estrutura de pastas, forbidden paths, scaffold BC e dependências inward — além do import-linter.                                                        |
| **Framework**          | pytest 8.x                                                                                                                                                      |
| **Ferramenta**         | `tests/architecture/` · `scripts/check_architecture.py` · import-linter · `make architecture` ([ADR-0023](../adr/0023-developer-tooling-architecture-tests.md)) |
| **Cobertura mínima**   | 100% dos paths forbidden (contracts, utils); 100% BC scaffolds esperados; import-linter contracts pass                                                          |
| **Quando executar**    | Every PR (blocking quando activo); local em mudanças `src/` structure                                                                                           |
| **Pipeline**           | `make architecture` → `check_architecture.py` + `pytest tests/architecture/` · merge em `make ci` (MIP Sprint 14)                                               |
| **Boas práticas**      | `_paths.py` single source of truth; testes parametrizados por BC; falhar com mensagem que cita ADR                                                              |
| **Anti-patterns**      | Duplicar checklist em script e teste com drift; testar lógica de negócio; hardcode paths sem manifest                                                           |
| **Definition of Done** | [ ] `tests/architecture/` implementado per ADR-0023 [ ] Forbidden paths scan pass [ ] `make architecture` em `make ci` [ ] ADR-0023 status actualizado          |

**Localização:** `tests/architecture/`

**Estado:** Partial — `tests/unit/test_import_linter_contracts.py` hoje; suite dedicada pending.

---

### 6.4 Mutation Tests

| Campo                  | Definição                                                                                                                              |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Medir qualidade dos testes unitários — mutantes no domain/application devem ser mortos pela suite.                                     |
| **Framework**          | mutmut                                                                                                                                 |
| **Ferramenta**         | mutmut · pytest como test runner · scope: `src/atlas/project_brain/domain/`, `application/`                                            |
| **Cobertura mínima**   | Mutation score **≥ 80%** domain (target Sprint 14); **≥ 70%** application                                                              |
| **Quando executar**    | Nightly (advisory); sprint close (blocking promotion); PR com label `mutation-check`                                                   |
| **Pipeline**           | Job `mutation` nightly · `mutmut run --paths-to-mutate src/atlas/project_brain/domain`                                                 |
| **Boas práticas**      | Focar em domain primeiro; investigar mutantes survived; não mutar infra/generated code                                                 |
| **Anti-patterns**      | Mutation em mappers/SQLAlchemy models; bloquear PR por score baixo antes de baseline; ignorar survived sem ticket                      |
| **Definition of Done** | [ ] Baseline mutation score registado [ ] Survived mutants triaged (fix test or justify) [ ] Nightly job verde ou advisory documentado |

**Localização:** config `mutmut.ini` ou `pyproject.toml`; relatório em `reports/mutation/`

---

### 6.5 Property Tests

| Campo                  | Definição                                                                                                                              |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar invariantes de VOs, IDs branded e funções puras com inputs gerados aleatoriamente — encontrar edge cases.                      |
| **Framework**          | Hypothesis + pytest                                                                                                                    |
| **Ferramenta**         | `hypothesis` · `@given` strategies · `@pytest.mark.property`                                                                           |
| **Cobertura mínima**   | Todo VO com validação: ≥1 property test; IDs: round-trip e rejection properties                                                        |
| **Quando executar**    | PR quando domain VOs alterados; nightly full                                                                                           |
| **Pipeline**           | `pytest -m property` · incluído em `make test` para domain (fast, <100 examples)                                                       |
| **Boas práticas**      | Strategies alinhadas ao domínio; `@settings(max_examples=100)` em CI; shrink on failure; testar `InvalidEntityIdError` etc.            |
| **Anti-patterns**      | Strategies que geram inputs impossíveis no domínio; property tests lentos no CI fast path; substituir unit tests essenciais            |
| **Definition of Done** | [ ] Property test para cada VO novo com regras de validação [ ] CI fast profile ≤ 5s adicional [ ] Falhas reproducíveis com `@example` |

**Localização:** `tests/unit/{bc}/domain/test_*_properties.py`

---

### 6.6 Contract Tests

| Campo                  | Definição                                                                                                                                                                             |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Garantir que todos os adapters implementam o port de forma substituível — mesmo comportamento semântico entre InMemory, SQLite, PostgreSQL.                                           |
| **Ferramenta**         | pytest · shared test class / parametrized fixtures · [test_repository_port_contract.py](../../tests/unit/atlas/project_brain/infrastructure/test_repository_port_contract.py) pattern |
| **Framework**          | pytest parametrization                                                                                                                                                                |
| **Cobertura mínima**   | 100% dos ports com ≥2 implementações; event serialization ACL: 100% eventos do catálogo                                                                                               |
| **Quando executar**    | Every PR que toca ports ou adapters; blocking                                                                                                                                         |
| **Pipeline**           | `pytest -m contract` · `tests/contract/`                                                                                                                                              |
| **Boas práticas**      | Contract suite definida uma vez; cada adapter `@pytest.mark.parametrize("repository", [...])`; assert semântica, não SQL                                                              |
| **Anti-patterns**      | Contract só no adapter mais usado; assert ordem de campos DB; duplicar contract por adapter copy-paste                                                                                |
| **Definition of Done** | [ ] Novo adapter passa contract suite existente [ ] Novo port inclui contract tests antes de merge [ ] Eventos no catálogo cobertos                                                   |

**Localização:** `tests/contract/{bc}/` + reutilização em `tests/unit/.../test_*_port_contract.py`

---

### 6.7 API Tests

| Campo                  | Definição                                                                                                                      |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Objetivo**           | Validar contrato HTTP — status codes, schemas JSON, headers, error mapping, auth (quando activo).                              |
| **Framework**          | pytest + FastAPI                                                                                                               |
| **Ferramenta**         | `TestClient` (Starlette) · `httpx` · OpenAPI schema validation (opcional: schemathesis)                                        |
| **Cobertura mínima**   | 100% endpoints públicos: happy + 4xx relevantes; auth endpoints 401/403/200                                                    |
| **Quando executar**    | Every PR com mudança `api/`; blocking                                                                                          |
| **Pipeline**           | `pytest tests/integration/.../test_api*.py` · `tests/api/`                                                                     |
| **Boas práticas**      | Testar via HTTP real (TestClient); não importar use cases directamente; validar body schema; testar correlation headers        |
| **Anti-patterns**      | Bypass HTTP chamando use case; assert string exact sem tolerância a campos opcionais; depender de dados seed globais           |
| **Definition of Done** | [ ] Endpoint novo com test API [ ] Error responses documentados testados [ ] Sem domain entity no assert JSON [ ] OpenAPI sync |

**Localização:** `tests/integration/{bc}/test_api_*.py` · futuro `tests/api/`

---

### 6.8 Performance Tests

| Campo                  | Definição                                                                                                             |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Detectar regressões de latência em hot paths — use cases, queries, serialization — antes de produção.                 |
| **Framework**          | pytest-benchmark                                                                                                      |
| **Ferramenta**         | `pytest-benchmark` · ATAM scenarios ([ATAM_ARCHITECTURE_SCENARIOS](../ATAM_ARCHITECTURE_SCENARIOS.md))                |
| **Cobertura mínima**   | Hot paths catalogados: baseline registrado; regressão > 20% fail nightly                                              |
| **Quando executar**    | Nightly; PR com label `perf`; sprint close                                                                            |
| **Pipeline**           | Job `performance` nightly · `pytest tests/performance/ --benchmark-only`                                              |
| **Boas práticas**      | Warmup iterations; comparar com baseline JSON stored; testar com dados representativos; isolar DB local               |
| **Anti-patterns**      | Benchmark em CI shared runner sem controle; micro-opt sem baseline; confundir perf com load                           |
| **Definition of Done** | [ ] Baseline commitado ou em artefacto CI [ ] Threshold definido [ ] Regressão investigada antes de merge se blocking |

**Localização:** `tests/performance/`

---

### 6.9 Load Tests

| Campo                  | Definição                                                                                                           |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar throughput e latência p95/p99 sob carga sustentada — ATAM-LAT-001, KPI throughput.                          |
| **Framework**          | k6 (preferred) ou Locust                                                                                            |
| **Ferramenta**         | Grafana k6 · scripts `tests/load/` · target staging                                                                 |
| **Cobertura mínima**   | Smoke: 50 VUs / 5 min health + CRUD Project Brain; release: 600 req/min target (MIP Sprint 15)                      |
| **Quando executar**    | Weekly; pre-release; após mudanças infra/DB pool                                                                    |
| **Pipeline**           | GitHub Actions `workflow_dispatch` · staging environment · artefactos JSON                                          |
| **Boas práticas**      | Ramp-up gradual; monitor DB connections; separar read/write scenarios; fail on p95 threshold                        |
| **Anti-patterns**      | Load test em prod; dados de produção; sem warm-up; conclusões de 10s de teste                                       |
| **Definition of Done** | [ ] Script versionado [ ] Threshold ATAM documentado [ ] Relatório anexado ao release [ ] Bottleneck ticket se fail |

**Localização:** `tests/load/` (k6 `.js` ou Locust `locustfile.py`)

---

### 6.10 Stress Tests

| Campo                  | Definição                                                                                                       |
| ---------------------- | --------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Encontrar ponto de ruptura — degradação graceful, backpressure, recovery após spike.                            |
| **Framework**          | k6 ou Locust                                                                                                    |
| **Ferramenta**         | k6 `stress` executors · chaos opcional (DB pause)                                                               |
| **Cobertura mínima**   | 1 cenário stress por release candidate; sistema não crash — 503/429 acceptable, não OOM                         |
| **Quando executar**    | Pre-release; pós-mudança broker/pool/event bus                                                                  |
| **Pipeline**           | Manual/semi-auto pre-release job · não em every PR                                                              |
| **Boas práticas**      | Documentar breaking point; verificar circuit breakers; logs/metrics durante stress                              |
| **Anti-patterns**      | Stress em CI PR; confundir com load baseline; ignorar recovery time                                             |
| **Definition of Done** | [ ] Relatório stress anexado ao RC [ ] Degradação graceful confirmada [ ] Action items para limites encontrados |

**Localização:** `tests/load/stress/` · `docs/audits/PERFORMANCE_AUDIT_REPORT.md` cross-ref

---

### 6.11 Snapshot Tests

| Campo                  | Definição                                                                                          |
| ---------------------- | -------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Detectar mudanças não intencionais em output serializado — event ACL, DTO wire, OpenAPI fragments. |
| **Framework**          | pytest + syrupy (preferred) ou json golden inline                                                  |
| **Ferramenta**         | `syrupy` · `--snapshot-update` controlado                                                          |
| **Cobertura mínima**   | 100% domain events via EventSerializationACL; DTOs API estáveis                                    |
| **Quando executar**    | PR que altera serialization/mappers; blocking quando introduzido                                   |
| **Pipeline**           | `pytest tests/snapshots/` · review obrigatório se snapshot update                                  |
| **Boas práticas**      | Snapshots pequenos e estáveis; excluir timestamps dinâmicos; PR separado para snapshot bulk update |
| **Anti-patterns**      | Snapshot de resposta HTTP completa com UUIDs; update snapshot sem review; snapshot de logs         |
| **Definition of Done** | [ ] Snapshot commitado [ ] Reviewer aprova diff snapshot [ ] Campos dinâmicos normalizados         |

**Localização:** `tests/snapshots/` · `__snapshots__/`

---

### 6.12 Golden Master

| Campo                  | Definição                                                                                                                         |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar pipelines complexos multi-step contra output de referência aprovado — event envelopes, export bundles, migration outputs. |
| **Framework**          | pytest                                                                                                                            |
| **Ferramenta**         | Fixtures JSON/YAML em `tests/golden/` · approval workflow no PR                                                                   |
| **Cobertura mínima**   | Event wire format v1; integration event envelope; outbox row serialization                                                        |
| **Quando executar**    | Release; PR que altera wire contract (com ADR)                                                                                    |
| **Pipeline**           | `pytest tests/golden/` · release gate                                                                                             |
| **Boas práticas**      | Versionar golden files (`v1/`); link ADR; diff legível no PR                                                                      |
| **Anti-patterns**      | Golden master sem versionamento; update em massa oculto em refactor; golden de comportamento não determinístico (LLM raw)         |
| **Definition of Done** | [ ] Golden file versionado [ ] ADR ou catalog reference [ ] Architect approval em wire change                                     |

**Localização:** `tests/golden/{version}/`

---

### 6.13 End-to-End (E2E)

| Campo                  | Definição                                                                                                            |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar fluxos completos utilizador/sistema — API → use case → DB → event → handler (Sprint 4+) em ambiente staging. |
| **Framework**          | pytest (API E2E) · Playwright (future UI)                                                                            |
| **Ferramenta**         | httpx async · TestClient (dev) · Docker compose staging · `@pytest.mark.e2e`                                         |
| **Cobertura mínima**   | Top 5 user journeys do PRD; auth flow; CreateProjectBrain → GET; event flow Sprint 4+                                |
| **Quando executar**    | Staging deploy; pre-release; nightly (smoke)                                                                         |
| **Pipeline**           | Job `e2e` pós-deploy staging · não blocking em every PR (cost)                                                       |
| **Boas práticas**      | Dados test isolados; cleanup; idempotent scenarios; health check primeiro                                            |
| **Anti-patterns**      | E2E duplicando unit/integration; flaky external services; E2E em CI sem staging                                      |
| **Definition of Done** | [ ] Journey documentado [ ] Staging verde [ ] < 5 min smoke suite [ ] Rollback testado                               |

**Localização:** `tests/e2e/` · partial today in `tests/integration/.../test_api_integration.py`

---

### 6.14 Security Tests

| Campo                  | Definição                                                                                                        |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Prevenir vulnerabilidades — injection, auth bypass, secrets exposure, dependency CVEs.                           |
| **Framework**          | pytest + scanners                                                                                                |
| **Ferramenta**         | `bandit` · `pip-audit` · pytest security tests · OWASP ZAP (pre-release opcional)                                |
| **Cobertura mínima**   | 100% auth endpoints; zero CVE critical/high; bandit high severity = 0                                            |
| **Quando executar**    | `pip-audit` every PR (Sprint 3+); bandit nightly; pen test pre-release                                           |
| **Pipeline**           | CI step `pip-audit` · nightly `bandit -r src/` · `pytest tests/security/`                                        |
| **Boas práticas**      | Test 401/403 explicitly; SQL injection payloads em inputs; secrets scanning no diff; fail-fast prod config tests |
| **Anti-patterns**      | Security só manual; ignorar pip-audit advisory; testar auth mock sempre pass                                     |
| **Definition of Done** | [ ] pip-audit clean [ ] Auth tests pass [ ] Security reviewer sign-off se auth/secrets [ ] Sem hardcoded secrets |

**Localização:** `tests/security/` · CI `.github/workflows/ci.yml`

---

### 6.15 AI Tests

| Campo                  | Definição                                                                                                                                                |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar AI Gateway — routing, timeout, retry, fallback, isolation ([ADR-0014](../adr/0014-ai-gateway-isolation.md)) sem depender de provider live no CI. |
| **Framework**          | pytest                                                                                                                                                   |
| **Ferramenta**         | `unittest.mock` / `pytest-httpx` · fake provider · optional sandbox API key nightly                                                                      |
| **Cobertura mínima**   | Gateway: 100% public methods; error paths timeout/rate limit; BCs nunca importam provider directamente                                                   |
| **Quando executar**    | PR com `ai_gateway/`; nightly smoke com sandbox key (optional)                                                                                           |
| **Pipeline**           | `pytest tests/ai/ -m ai` · mock default em CI                                                                                                            |
| **Boas práticas**      | Mock at HTTP boundary; test contract de request/response; verify no domain import openai                                                                 |
| **Anti-patterns**      | CI depende de OpenAI live; assert texto LLM exact; testar prompt no domain layer                                                                         |
| **Definition of Done** | [ ] Gateway mocked tests pass [ ] import-linter ai_gateway isolation [ ] Timeout/retry covered [ ] Cost cap config tested                                |

**Localização:** `tests/ai/gateway/`

---

### 6.16 Prompt Tests

| Campo                  | Definição                                                                                                        |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Regressão de prompts — template structure, variable injection, guardrails, output schema (structured output).    |
| **Framework**          | pytest                                                                                                           |
| **Ferramenta**         | Prompt fixtures YAML · snapshot de template hash · mock LLM com canned response · `deepeval` (optional advisory) |
| **Cobertura mínima**   | 100% prompts versionados em repo; variáveis obrigatórias injectadas; schema validation pass                      |
| **Quando executar**    | PR que altera `prompts/`; nightly eval advisory                                                                  |
| **Pipeline**           | `pytest tests/ai/prompts/` · blocking on schema/structure; eval score nightly                                    |
| **Boas práticas**      | Prompts versionados (`v1/`); test missing variable raises; constitution guardrails asserted in template          |
| **Anti-patterns**      | Prompt inline no código sem test; assert LLM creativity; prompt change sem version bump                          |
| **Definition of Done** | [ ] Prompt fixture test [ ] Schema validation [ ] Guardrail strings present [ ] Version documented               |

**Localização:** `tests/ai/prompts/` · prompts em `src/ai_gateway/prompts/`

---

### 6.17 RAG Tests

| Campo                  | Definição                                                                                                         |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Validar retrieval quality — precision/recall em corpus fixo, chunking, embedding pipeline, citation traceability. |
| **Framework**          | pytest                                                                                                            |
| **Ferramenta**         | Fixed eval dataset · `ragas` ou métricas custom · vector store test container                                     |
| **Cobertura mínima**   | Eval set ≥ 20 Q&A pairs baseline; precision@k ≥ threshold sprint-defined; citation link present                   |
| **Quando executar**    | Nightly; PR com mudança retrieval/chunking; **not** every PR (cost)                                               |
| **Pipeline**           | Nightly job `rag-eval` · artefacto metrics JSON                                                                   |
| **Boas práticas**      | Dataset versionado; deterministic chunking tests; separate unit (chunker) from eval (quality)                     |
| **Anti-patterns**      | Eval em prod data; flaky threshold; RAG test sem fixed corpus; conflar com prompt tests                           |
| **Definition of Done** | [ ] Eval dataset commitado [ ] Metrics ≥ threshold ou regression justified [ ] Traceability test pass             |

**Localização:** `tests/rag/` · `tests/rag/fixtures/corpus/`

---

### 6.18 Observability Tests

| Campo                  | Definição                                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------------------------- |
| **Objetivo**           | Garantir logs estruturados, métricas emitidas, trace propagation e error correlation — ATAM trace ≥ 95%.   |
| **Framework**          | pytest                                                                                                     |
| **Ferramenta**         | `caplog` · OpenTelemetry test exporter · prometheus client mock · `structlog` capture                      |
| **Cobertura mínima**   | Request path: correlation_id present; errors log level ERROR; critical ops have metrics                    |
| **Quando executar**    | PR com middleware/logging; staging smoke; sprint close                                                     |
| **Pipeline**           | `pytest tests/observability/` · staging validation manual checklist                                        |
| **Boas práticas**      | Assert log fields (not full message); trace span names stable; no PII in log tests fixtures                |
| **Anti-patterns**      | Test log exact string; observability só em prod manual; metrics without assert                             |
| **Definition of Done** | [ ] correlation_id test [ ] Error path logs ERROR [ ] Span/metric key present [ ] ATAM trace scenario pass |

**Localização:** `tests/observability/`

---

## 7. Matriz PR → Testes Obrigatórios

| Mudança no PR          | Testes obrigatórios                  |
| ---------------------- | ------------------------------------ |
| Domain entity/VO/event | Unit + Property (se VO)              |
| Use case               | Unit (happy + error)                 |
| Port novo              | Unit + Contract                      |
| Adapter/repository     | Unit mapper + Integration + Contract |
| API endpoint           | API + Integration                    |
| Migration              | Integration migration test           |
| Event serialization    | Snapshot + Golden + Unit ACL         |
| `src/` structure       | Architecture + import-lint           |
| Auth/security          | Security + API                       |
| AI gateway             | AI + import-lint isolation           |
| Prompt template        | Prompt tests                         |
| RAG pipeline           | RAG unit + nightly eval              |
| Middleware/logging     | Observability + API                  |

---

## 8. Fixtures e Dados de Teste

| Fixture                | Scope    | Uso                                               |
| ---------------------- | -------- | ------------------------------------------------- |
| `container`            | function | DI fresh ([conftest.py](../../tests/conftest.py)) |
| `in_memory_repository` | function | Unit/integration sem DB                           |
| `sqlite_session`       | function | Integration com tmp DB                            |
| `postgres_session`     | function | `@pytest.mark.postgres`                           |
| `test_client`          | function | API tests                                         |
| `frozen_time`          | function | Events/com timestamps (freezegun optional)        |

**Dados sensíveis:** nunca prod; factories com `factory_boy` opcional Sprint 5+.

---

## 9. Definition of Done — Global (Teste)

Um incremento está **Done** do ponto de vista de testes quando:

- [ ] Tipo(s) de teste aplicáveis da §7 implementados
- [ ] `make ci` verde local e remoto
- [ ] Cobertura mínima da camada tocada (§5) atingida ou justificada no PR
- [ ] Sem testes skipped novos sem issue link
- [ ] Sem flakiness reproduzida 3x local
- [ ] Markers correctos (`postgres`, `slow`, etc.)
- [ ] Test plan no PR template preenchido
- [ ] [CODE_REVIEW_CHECKLIST §9–10](../governance/templates/CODE_REVIEW_CHECKLIST.md) satisfeito pelo reviewer

---

## 10. Roadmap de Activação

| Phase         | MIP Sprint | Entregáveis teste                                                         |
| ------------- | ---------- | ------------------------------------------------------------------------- |
| **Now**       | Sprint 2   | Unit, integration, API, import-lint, partial contract                     |
| **Sprint 3**  | MIP 3–4    | Postgres CI, outbox integration, snapshot ACL, pip-audit, contract events |
| **Sprint 5**  | MIP 5–6    | Security auth tests, E2E journeys, property VOs                           |
| **Sprint 7**  | MIP 7–8    | AI tests, prompt tests, RAG baseline                                      |
| **Sprint 11** | MIP 11     | Perf, load smoke, observability                                           |
| **Sprint 14** | MIP 14     | Architecture tests blocking, coverage fail_under, mutation nightly        |
| **Sprint 15** | MIP 15     | Stress, full load ATAM, pen test, release golden                          |

---

## 11. Referências

| Documento                                                                                                                           | Relação                                        |
| ----------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| [GOVERNANCE](../GOVERNANCE.md)                                                                                                      | Quality gates §12                              |
| [ARCHITECTURE_QUALITY_GATES](../ARCHITECTURE_QUALITY_GATES.md)                                                                      | Coverage, CI, architecture gates               |
| [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md)                                                  | Quality gates authority — ENG06                |
| [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md)                                                                      | Test type authority — ENG07                    |
| [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md)                                                                    | QG-12 · QG-13 authority — ENG09                |
| [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md)                                                          | QG-17–20 authority — ENG10                     |
| [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                      | QG-09–11 · ATAM — ENG11                        |
| [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                            | Test scaffolds · validate — ENG12              |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | Contract · unit · integration — IMP01          |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | Lifecycle · recovery · health — IMP02          |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Consistency · migration · contract — IMP03     |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Inference · graph · contract — IMP04           |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Classification · resolution · contract — IMP05 |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Composition · validation · contract — IMP06    |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Planning · optimization · contract — IMP07     |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | Execution · recovery · contract — IMP08        |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Coordination · load · contract — IMP09         |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Security · invoke · contract — IMP10           |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Recovery · lifecycle · contract — IMP11        |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | Flow · history · contract — IMP12              |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | Interaction · accessibility · contract — IMP13 |
| [CODE_REVIEW_PROCESS](../governance/CODE_REVIEW_PROCESS.md)                                                                         | Checklist testes no review                     |
| [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md)                                                                     | Architecture tests                             |
| [DEVELOPMENT.md](../../DEVELOPMENT.md)                                                                                              | Comandos locais                                |
| [MASTER_IMPLEMENTATION_PLAN](../MASTER_IMPLEMENTATION_PLAN.md)                                                                      | Sprint test deliverables                       |

---

## 12. Document History

| Version | Date       | Changes                                               |
| ------- | ---------- | ----------------------------------------------------- |
| 1.0     | 2026-07-23 | Estratégia inicial — 18 tipos de teste, pipeline, DoD |
