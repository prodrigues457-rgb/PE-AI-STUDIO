# Testing Architecture

## ENG-07 — Autoridade Máxima sobre Arquitectura de Testes

| Field                      | Value                                                                                                                                                                |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | ENG07-PEAI-2026                                                                                                                                                      |
| **Version**                | 1.0                                                                                                                                                                  |
| **Status**                 | **Active — Maximum Testing Architecture Authority**                                                                                                                  |
| **Owner**                  | Test Architect · QA Lead                                                                                                                                             |
| **Co-owners**              | Chief Software Architect · Platform Engineering                                                                                                                      |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #104                                                                                           |
| **Parent authority**       | [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01 · [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06      |
| **Architecture alignment** | [Testing Strategy](../testing/TESTING_STRATEGY.md) · [Test Matrix](../testing/TEST_MATRIX.md) · [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) §12 |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                           |
| **Horizon**                | Permanent — test types evolve via EDR + MEP sprint gates                                                                                                             |
| **Nature**                 | **Testing layer** — test taxonomy · layout · matrix — no product logic                                                                                               |

**Autoridade:** Este documento define **oficialmente** a Testing Architecture do PE AI Studio.

Estabelece tipos de teste, layout físico, matriz de obrigatoriedade, integração com quality gates e regras normativas para toda a plataforma.

**Nenhum componente entra em produção sem conformar esta arquitectura.**

---

## Distinção inviolável

| Documento                                                            | Pergunta                                      | Escopo                               |
| -------------------------------------------------------------------- | --------------------------------------------- | ------------------------------------ |
| **Testing Architecture (este doc)**                                  | _Como a arquitectura de testes é organizada?_ | Test types · layout · matrix — ENG07 |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)  | _Como a qualidade é garantida e medida?_      | Gates · validation · reports — ENG06 |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                   | _Como executar testes no dia-a-dia?_          | Fixtures · DoD · sprint phases       |
| [Test Matrix](../testing/TEST_MATRIX.md)                             | _Quais testes cada componente exige?_         | Component × test — TMX-PEAI-2026     |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md) §12 | _Onde vivem os testes no repo?_               | Physical paths — DEV01               |

---

## Princípio Arquitetural Oficial

> _"A Testing Architecture estabelece o sistema oficial de tipos, layout e matriz de testes do PE AI Studio, assegurando que cada componente possui cobertura estruturada, rastreável e alinhada com os quality gates antes de merge e release."_

---

## Official Testing Graph

O **Testing Graph (TST Graph)** — node type `TST_*`:

```
Engineering Governance (ENG01)
    ↓
Quality Assurance Architecture (ENG06)
    ↓
Testing Architecture (ENG07)
    ↓
Test Types (Unit · Integration · Contract · Regression · Platform · Golden · E2E · Snapshot · Performance)
    ↓
Testing Matrix (TMX — Component × Test)
    ↓
Physical Layout (tests/ tree)
    ↓
Quality Gates (PR · CI · Sprint · Release)
```

---

## 1. Mission

Definir a **arquitectura oficial de testes** — tipos normativos, layout físico, matriz de obrigatoriedade, markers pytest, tiers de execução e integração com [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06.

**Baseline actual:** pytest 8.x · 173 testes · `tests/unit/` + `tests/integration/` · `make ci` blocking.

---

## 2. Test Pyramid & Tiers

### 2.1 Official pyramid

```
                    ┌─────────────┐
                    │  E2E · Golden│  Release / Staging
                    ├─────────────┤
                    │ Performance  │  Nightly / Pre-release
                    ├─────────────┤
                    │  Platform    │  PR (plugins) · Nightly (runtime)
                    ├─────────────┤
                    │ Integration  │  PR blocking
                    ├─────────────┤
                    │ Contract     │  PR blocking (partial → full)
                    ├─────────────┤
                    │ Unit         │  PR blocking — majority
                    └─────────────┘
```

### 2.2 Execution tiers

| Tier        | Test types active                                      | Command              | Gate                         |
| ----------- | ------------------------------------------------------ | -------------------- | ---------------------------- |
| **PR**      | Unit · Integration · Contract (partial) · Architecture | `make ci`            | Blocking — ENG06R1           |
| **PR + DB** | + PostgreSQL integration                               | `pytest -m postgres` | Blocking when schema touched |
| **Sprint**  | + Coverage threshold · docs-check                      | `make ci` + coverage | Sprint gate — ENG06R9        |
| **Nightly** | + Performance · Mutation · Platform (runtime)          | Scheduled CI         | Advisory → blocking          |
| **Release** | + E2E · Golden · Regression full · Snapshot            | Full pipeline        | Release gate — ENG06R11      |

### 2.3 Mapping to ENG06 gates

| ENG07 test type              | ENG06 gate step | QG Registry   |
| ---------------------------- | --------------- | ------------- |
| Unit Tests                   | PR step 3       | QG-07         |
| Integration Tests            | PR step 4       | QG-07         |
| Contract Tests               | PR step 7       | QG-05         |
| Architecture (import-linter) | PR step 5       | QG-01 · QG-04 |
| Performance Tests            | Nightly         | QG-09         |
| E2E · Golden                 | Release         | QG-10 · QG-11 |
| Documentation                | Sprint          | QG-25         |

---

## 3. Unit Tests

### 3.1 Purpose

Validate domain rules, application use cases, mappers (pure logic), and API handlers **without I/O** — fastest feedback loop.

### 3.2 Scope

| Layer                     | What to test                                       | Location                          |
| ------------------------- | -------------------------------------------------- | --------------------------------- |
| **Domain**                | Entities · VOs · aggregates · domain services      | `tests/unit/{bc}/domain/`         |
| **Application**           | Use cases · commands · handlers                    | `tests/unit/{bc}/application/`    |
| **Infrastructure (pure)** | Mappers · serializers · pure adapters              | `tests/unit/{bc}/infrastructure/` |
| **API**                   | Routers · dependencies · status codes (TestClient) | `tests/unit/{bc}/api/`            |
| **Shared kernel**         | Branded types · errors · events                    | `tests/unit/shared/domain/`       |

### 3.3 Policy

| Policy        | Value                                                                 |
| ------------- | --------------------------------------------------------------------- |
| **Isolation** | No DB · no HTTP · no LLM · no filesystem (except tmp in mapper tests) |
| **Speed**     | < 100ms per test · full unit suite < 30s                              |
| **Coverage**  | Domain ≥ 90% · Application ≥ 85% (target)                             |
| **Naming**    | `test_{behavior}_{condition}.py` · `test_{entity}_{scenario}`         |
| **Fixtures**  | `conftest.py` per BC · shared in `tests/conftest.py`                  |

### 3.4 Sprint 2 baseline

| Path                                             | Tests                              | Status    |
| ------------------------------------------------ | ---------------------------------- | --------- |
| `tests/unit/shared/domain/`                      | Branded types · aggregate · errors | ✅ Active |
| `tests/unit/atlas/project_brain/domain/`         | Entities · workflow · constraints  | ✅ Active |
| `tests/unit/atlas/project_brain/application/`    | Use cases · commands               | ✅ Active |
| `tests/unit/atlas/project_brain/infrastructure/` | Mappers · in-memory repo           | ✅ Active |
| `tests/unit/atlas/project_brain/api/`            | Router · app · dependencies        | ✅ Active |

### 3.5 Commands

```bash
pytest tests/unit/                    # all unit
pytest tests/unit/atlas/project_brain/  # BC scoped
make test                             # full suite (unit + integration)
```

---

## 4. Integration Tests

### 4.1 Purpose

Validate adapters with **real persistence**, transaction boundaries, DI wiring, and HTTP stack end-to-end within a bounded context.

### 4.2 Scope

| Adapter type          | Validates                               | Location                                    |
| --------------------- | --------------------------------------- | ------------------------------------------- |
| **Repository**        | CRUD · transactions · mapper round-trip | `tests/integration/{bc}/`                   |
| **API + persistence** | HTTP → use case → DB                    | `tests/integration/{bc}/test_api_*`         |
| **Migrations**        | Alembic up/down                         | `tests/integration/{bc}/test_migrations.py` |
| **Event outbox**      | Commit · publish · rollback             | `tests/integration/{bc}/events/` (target)   |

### 4.3 Policy

| Policy                    | Value                                                             |
| ------------------------- | ----------------------------------------------------------------- |
| **DB isolation**          | Transaction rollback or tmp SQLite per test                       |
| **PostgreSQL**            | `@pytest.mark.postgres` — requires `DATABASE_URL`                 |
| **Default CI**            | SQLite / in-memory — blocking in `make ci`                        |
| **No domain duplication** | Business rules tested in unit — integration validates wiring only |
| **Fixtures**              | `container` · `db_session` · `client` (TestClient + real DI)      |

### 4.4 Sprint 2 baseline

| Path                                                                        | Validates | Status    |
| --------------------------------------------------------------------------- | --------- | --------- |
| `tests/integration/atlas/project_brain/test_api_integration.py`             | API stack | ✅ Active |
| `tests/integration/atlas/project_brain/test_api_persistence_integration.py` | API + DB  | ✅ Active |

### 4.5 Commands

```bash
pytest tests/integration/
pytest -m postgres tests/integration/   # PostgreSQL service required
```

---

## 5. Contract Tests

### 5.1 Purpose

Preserve **public ports**, event schemas, OpenAPI contracts, and cross-BC boundaries — detect breaking changes before merge.

### 5.2 Contract categories

| Category                | Source                                                                      | Validates                               |
| ----------------------- | --------------------------------------------------------------------------- | --------------------------------------- |
| **Port contracts**      | Repository · gateway ports                                                  | Method signatures · behavior invariants |
| **Event schemas**       | Domain events · integration events                                          | Serialization · versioning              |
| **OpenAPI / REST**      | Public API routers                                                          | Request/response schema · status codes  |
| **Import contracts**    | import-linter · ENG05                                                       | Forbidden imports · BC boundaries       |
| **Public API registry** | [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md) | ~186 APIs · 30 contracts                |

### 5.3 Layout

```
tests/
├── contract/                       # Port & schema contracts (target)
│   └── atlas/project_brain/
├── unit/test_import_linter_contracts.py   # import-linter smoke — Sprint 2
└── unit/atlas/project_brain/infrastructure/
    └── test_repository_port_contract.py   # Port contract — Sprint 2
```

### 5.4 Policy

| Policy              | Value                                                         |
| ------------------- | ------------------------------------------------------------- |
| **Blocking**        | Port contract + import-linter — PR gate                       |
| **Breaking change** | Requires ADR + Public Contract Registry update                |
| **Tooling**         | import-linter · schemathesis (target) · openapi-diff (target) |
| **Registry sync**   | Every public API change updates PCR                           |

### 5.5 Sprint 2 baseline

| Contract                    | File                                         | Status      |
| --------------------------- | -------------------------------------------- | ----------- |
| import-linter BC boundaries | `tests/unit/test_import_linter_contracts.py` | ✅ Active   |
| Repository port             | `test_repository_port_contract.py`           | ✅ Active   |
| OpenAPI diff                | —                                            | 🎯 Sprint 3 |
| Event schema registry       | —                                            | 🎯 Sprint 4 |

---

## 6. Regression Tests

### 6.1 Purpose

**Freeze** reproduction of fixed bugs — prevent recurrence of P0/P1 defects across releases.

### 6.2 Policy

| Policy           | Value                                                   |
| ---------------- | ------------------------------------------------------- |
| **Trigger**      | Every P0/P1 bug fix adds regression test — ENG07R4      |
| **Immutability** | Test case frozen after merge — change requires ticket   |
| **Naming**       | `test_regression_{ticket_id}_{summary}.py`              |
| **Location**     | `tests/regression/{bc}/`                                |
| **Gate**         | PR blocking when regression suite exists for touched BC |

### 6.3 Layout

```
tests/regression/
├── atlas/project_brain/
│   └── test_regression_ISSUE_123_workflow_state.py
├── shared/
└── README.md                       # regression index · ticket mapping
```

### 6.4 Sprint 2 baseline

| Status      | Notes                                              |
| ----------- | -------------------------------------------------- |
| 📋 Scaffold | Directory planned in MONOREPO §12 — no entries yet |

---

## 7. Platform Tests

### 7.1 Purpose

Validate **host-specific** subsystems — Rhino plugin, Grasshopper components, Runtime host, and cross-platform SDK bindings.

### 7.2 Platform categories

| Platform        | Architecture doc | Test location             | Mock strategy            |
| --------------- | ---------------- | ------------------------- | ------------------------ |
| **Rhino**       | DEV04–DEV07      | `tests/rhino/`            | RhinoCommon mocked       |
| **Grasshopper** | DEV08–DEV19      | `tests/grasshopper/`      | GH runtime mocked        |
| **Runtime**     | DEV03            | `tests/runtime/`          | Operating Session mocked |
| **Core SDK**    | DEV02            | `tests/core-sdk/`         | Pure · no host           |
| **C# plugins**  | ENG03 packages   | `tests/plugins/` (target) | xUnit · NSubstitute      |

### 7.3 Layout (target — MONOREPO §12)

```
tests/
├── runtime/                # Operating Session · OIE pipeline
├── rhino/
│   ├── observers/          # DEV05 — event translation
│   ├── command-engine/     # DEV06 — transaction · rollback
│   └── context-sync/       # DEV07 — snapshot · delta
├── grasshopper/
│   ├── definition-model/   # DEV09
│   ├── execution/          # DEV12
│   └── generation/         # DEV17
└── core-sdk/               # Cognitive nucleus — DEV02
```

### 7.4 Policy

| Policy                | Value                                         |
| --------------------- | --------------------------------------------- |
| **Plugin release**    | Platform tests mandatory — ENG07R5            |
| **CI tier**           | PR for changed plugin · Nightly full platform |
| **No real CAD in CI** | All host APIs mocked or stubbed               |
| **Golden coupling**   | Plugin outputs may reference `tests/golden/`  |

### 7.5 Sprint 2 baseline

| Platform             | Status                       |
| -------------------- | ---------------------------- |
| Python core (`src/`) | ✅ Unit + integration active |
| Rhino / GH / Runtime | 📋 Planned — MEP S4+         |

---

## 8. Golden Files

### 8.1 Purpose

**Golden master** comparison — deterministic outputs (exports, renders, serialized graphs, API responses) compared against approved reference files.

### 8.2 Golden categories

| Category            | Output type              | Location                 |
| ------------------- | ------------------------ | ------------------------ |
| **API responses**   | JSON fixtures            | `tests/golden/api/{bc}/` |
| **Event payloads**  | JSON · protobuf          | `tests/golden/events/`   |
| **Exports**         | DXF · PDF · IFC (target) | `tests/golden/exports/`  |
| **Graph snapshots** | Parametric graph JSON    | `tests/golden/graphs/`   |
| **Plugin renders**  | Image · mesh hash        | `tests/golden/renders/`  |

### 8.3 Policy

| Policy              | Value                                                    |
| ------------------- | -------------------------------------------------------- |
| **Version control** | Golden files committed — reviewed on change              |
| **Update process**  | Intentional change requires PR review + ENG07R6 sign-off |
| **Gate**            | Release gate — blocking for plugin/app releases          |
| **Tooling**         | Custom comparators · perceptual hash for images (target) |
| **Size limit**      | Binary assets < 1MB per file · LFS for larger (target)   |

### 8.4 Layout

```
tests/golden/
├── api/
├── events/
├── exports/
├── graphs/
├── renders/
└── MANIFEST.yaml           # golden index · approval metadata
```

### 8.5 Sprint 2 baseline

| Status     | Notes                          |
| ---------- | ------------------------------ |
| 📋 Planned | Sprint 4+ per TESTING_STRATEGY |

---

## 9. E2E Tests

### 9.1 Purpose

Validate **full user journeys** across multiple bounded contexts, real services, and staging environment — final confidence before release.

### 9.2 E2E categories

| Category          | Scope                     | Environment                |
| ----------------- | ------------------------- | -------------------------- |
| **API E2E**       | Multi-BC HTTP flows       | Staging · docker-compose   |
| **Cognitive E2E** | Intent → plan → execution | Staging + mocked LLM       |
| **Plugin E2E**    | Rhino/GH user workflow    | Manual + automated staging |
| **Release smoke** | Critical path post-deploy | Production canary          |

### 9.3 Layout

```
tests/e2e/
├── api/                    # HTTP journey tests
├── cognitive/              # Intent pipeline (target)
├── smoke/                  # Release smoke — minimal
└── conftest.py             # staging fixtures · env guards
```

### 9.4 Policy

| Policy          | Value                                       |
| --------------- | ------------------------------------------- |
| **Environment** | Staging only — never production write in CI |
| **Gate**        | Release gate — ENG07R7                      |
| **Flakiness**   | Zero tolerance — quarantine within 24h      |
| **Data**        | Seeded fixtures · teardown guaranteed       |
| **LLM**         | Recorded responses · no live API in CI      |

### 9.5 Sprint 2 baseline

| Status     | Notes                                                                |
| ---------- | -------------------------------------------------------------------- |
| 🔶 Partial | API integration covers single-BC flows; full E2E staging — Sprint 5+ |

---

## 10. Snapshot Tests

### 10.1 Purpose

Detect **unintentional changes** in serializers, DTOs, API response shapes, and event payloads via stored snapshots.

### 10.2 Snapshot categories

| Category                | Tool (target)            | Location                   |
| ----------------------- | ------------------------ | -------------------------- |
| **JSON responses**      | syrupy · pytest-snapshot | `tests/snapshots/{bc}/`    |
| **Event serialization** | inline snapshot          | `tests/snapshots/events/`  |
| **OpenAPI spec**        | spec snapshot            | `tests/snapshots/openapi/` |

### 10.3 Policy

| Policy              | Value                                                    |
| ------------------- | -------------------------------------------------------- |
| **Update approval** | Snapshot update requires explicit PR review — ENG07R8    |
| **CI command**      | `pytest tests/snapshots/ --snapshot-update` (local only) |
| **Blocking**        | PR when serializers touched (Sprint 3+)                  |
| **Diff clarity**    | Failures show inline diff — no silent pass               |

### 10.4 Layout

```
tests/snapshots/
├── atlas/project_brain/
├── shared/
└── __snapshots__/          # syrupy default dir per test module
```

### 10.5 Sprint 2 baseline

| Status     | Notes                         |
| ---------- | ----------------------------- |
| 📋 Planned | Sprint 3 per TESTING_STRATEGY |

---

## 11. Performance Tests

### 11.1 Purpose

Enforce **latency**, throughput, and resource budgets — prevent performance regressions in critical paths.

### 11.2 Performance categories

| Category             | Metric                    | Tool                    |
| -------------------- | ------------------------- | ----------------------- |
| **Micro-benchmarks** | Function latency p95      | pytest-benchmark        |
| **API latency**      | Endpoint p95 · p99        | locust · k6 (target)    |
| **Load**             | RPS · concurrent sessions | locust (target)         |
| **Stress**           | Breaking point · recovery | pre-release only        |
| **Memory**           | Heap · connection pool    | tracemalloc · profiling |

### 11.3 Layout

```
tests/performance/
├── benchmarks/             # pytest-benchmark — domain hot paths
├── api/                    # endpoint latency
├── load/                   # locust scenarios (target)
└── baselines/
    └── BASELINE.json       # approved thresholds — ENG07R9
```

### 11.4 Policy

| Policy            | Value                                                   |
| ----------------- | ------------------------------------------------------- |
| **Baseline file** | `tests/performance/baselines/BASELINE.json` — versioned |
| **Regression**    | > 20% degradation fails nightly — ENG11R2 · QG-09       |
| **Gate**          | Nightly advisory → Release blocking (MIP S11)           |
| **Scope**         | Domain pure functions · API hot paths · event pipeline  |
| **Environment**   | Dedicated CI runner — no shared noisy neighbor          |

### 11.5 Sprint 2 baseline

| Status     | Notes                              |
| ---------- | ---------------------------------- |
| 📋 Planned | MIP Sprint 11 per TESTING_STRATEGY |

---

## 12. Testing Matrix

### 12.1 Authority

The **Testing Matrix** ([TEST_MATRIX.md](../testing/TEST_MATRIX.md) — TMX-PEAI-2026) is the **authoritative** Component × Test mapping. ENG07 defines test types; TMX assigns them to each component.

| Document             | Role                                   |
| -------------------- | -------------------------------------- |
| **ENG07 (this doc)** | Test type definitions · layout · rules |
| **TMX**              | Per-component mandatory test profile   |
| **ENG06**            | Gate enforcement of matrix compliance  |
| **TESTING_STRATEGY** | Execution playbook · fixtures · DoD    |

### 12.2 Matrix structure

| Dimension      | Values                                                                                        |
| -------------- | --------------------------------------------------------------------------------------------- |
| **Components** | C-01 → C-40 (40 components)                                                                   |
| **Test types** | Unit · Integration · Contract · Regression · Platform · Golden · E2E · Snapshot · Performance |
| **Obligation** | **M** Mandatory · **A** Advisory · **P** Planned · **—** N/A                                  |
| **Coverage**   | Line % · branch % per layer                                                                   |
| **Gate tier**  | PR · Nightly · Release                                                                        |

### 12.3 Summary matrix (test type × tier)

| Test type   | PR              | Sprint | Nightly | Release |
| ----------- | --------------- | ------ | ------- | ------- |
| Unit        | **M**           | **M**  | **M**   | **M**   |
| Integration | **M**           | **M**  | **M**   | **M**   |
| Contract    | **M** (partial) | **M**  | **M**   | **M**   |
| Regression  | A               | **M**  | **M**   | **M**   |
| Platform    | P               | A      | **M**   | **M**   |
| Golden      | —               | A      | A       | **M**   |
| E2E         | —               | A      | A       | **M**   |
| Snapshot    | P               | **M**  | **M**   | **M**   |
| Performance | —               | A      | **M**   | **M**   |

### 12.4 Component profile example (C-04 Project Brain Domain)

| Field               | Specification                                               |
| ------------------- | ----------------------------------------------------------- |
| **Mandatory types** | Unit · Property · Architecture                              |
| **Min coverage**    | ≥ 90% lines · ≥ 85% branches                                |
| **Framework**       | pytest · Hypothesis                                         |
| **When**            | Every PR                                                    |
| **Pipeline**        | `make ci` → `pytest tests/unit/atlas/project_brain/domain/` |
| **Approval**        | Zero failures · mutation advisory                           |

Full profiles: [TEST_MATRIX.md](../testing/TEST_MATRIX.md) §3.

### 12.5 Matrix compliance gate

| Check                           | Owner          | Gate              |
| ------------------------------- | -------------- | ----------------- |
| Component has TMX profile       | Test Architect | Sprint planning   |
| Mandatory types implemented     | Feature team   | PR review         |
| Coverage meets profile          | QA Lead        | Sprint gate       |
| Matrix updated on new component | Test Architect | ENG03 package add |

---

## 13. Physical Layout & Markers

### 13.1 Official tests/ tree

```
tests/
├── conftest.py                 # global fixtures · markers
├── unit/                       # §3 — fast · isolated
├── integration/                # §4 — adapters · DB
├── contract/                   # §5 — ports · schemas (target)
├── regression/                 # §6 — frozen bug repro
├── runtime/                    # §7 — DEV03
├── rhino/                      # §7 — DEV04–07
├── grasshopper/                # §7 — DEV08–19
├── core-sdk/                   # §7 — DEV02
├── e2e/                        # §9 — staging journeys
├── golden/                     # §8 — golden master
├── snapshots/                  # §10 — syrupy
├── performance/                # §11 — benchmarks
├── architecture/               # ADR-0023 — layer tests (target)
├── security/                   # auth · injection
└── ai/                         # gateway · prompts · RAG (target)
```

### 13.2 pytest markers (official)

| Marker           | Meaning                                     | CI tier         |
| ---------------- | ------------------------------------------- | --------------- |
| `postgres`       | Requires PostgreSQL `DATABASE_URL`          | PR + PG service |
| `slow`           | > 1s — excluded from fast path (target)     | Nightly         |
| `e2e`            | Staging environment required (target)       | Release         |
| `platform:rhino` | Rhino subsystem (target)                    | PR (plugin)     |
| `platform:gh`    | Grasshopper subsystem (target)              | PR (plugin)     |
| `performance`    | Benchmark — non-blocking fast path (target) | Nightly         |
| `property`       | Hypothesis property test (target)           | PR (domain)     |

Current `pyproject.toml` markers: `postgres` only — expand per MEP.

### 13.3 Traceability header

Every test module **should** declare architecture reference:

```python
"""Tests ATLAS-PB-DOM — Project Brain domain.
Architecture: docs/development/MONOREPO_ARCHITECTURE.md §5
Matrix: docs/testing/TEST_MATRIX.md C-04
"""
```

---

## 14. CI Integration

### 14.1 make ci pipeline (Sprint 2)

```
ruff check → mypy → pytest → import-linter
```

pytest executes `tests/unit/` + `tests/integration/` — 173 tests baseline.

### 14.2 Future CI matrix (target)

| Job           | Scope                             | Types                               |
| ------------- | --------------------------------- | ----------------------------------- |
| `ci-fast`     | `make ci`                         | Unit · Integration · Contract smoke |
| `ci-postgres` | `pytest -m postgres`              | Integration PG                      |
| `ci-platform` | `pytest -m "platform"`            | Rhino · GH · Runtime                |
| `ci-nightly`  | performance · mutation · security | Nightly types                       |
| `ci-release`  | e2e · golden · regression full    | Release types                       |

Authority for gate blocking: [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06.

---

## 15. Rules

| Rule         | Statement                                                                                                                         |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| **ENG07R1**  | Todo package T0+ deve possuir testes unitários para API pública de domain e application.                                          |
| **ENG07R2**  | Testes de integração devem usar adapters reais ou test doubles aprovados — nunca mock silencioso de persistência em integration/. |
| **ENG07R3**  | Todo port público e endpoint REST deve possuir contract test antes de GA.                                                         |
| **ENG07R4**  | Todo bug P0/P1 corrigido adiciona teste de regressão congelado em `tests/regression/`.                                            |
| **ENG07R5**  | Release de plugin Rhino/Grasshopper exige platform tests verdes.                                                                  |
| **ENG07R6**  | Alteração de golden file exige review explícito e entrada no golden MANIFEST.                                                     |
| **ENG07R7**  | E2E tests executados em staging antes do release gate.                                                                            |
| **ENG07R8**  | Atualização de snapshot exige aprovação explícita no PR — nunca auto-merge de snapshot diff.                                      |
| **ENG07R9**  | Performance regression > 10% sobre baseline exige ADR ou ticket de justificação.                                                  |
| **ENG07R10** | Testing Matrix (TMX) é autoritativa — nenhum componente entra em produção sem perfil TMX.                                         |
| **ENG07R11** | Zero testes flaky em suites blocking — quarentena em 24h ou fix.                                                                  |
| **ENG07R12** | Testing Architecture permanece compatível com AR01 · ENG01 · ENG06.                                                               |

**Status:** Frozen — new test types require EDR + ENG07 amendment.

---

## 16. Compatibility Declaration

| Scope        | Reference                  | Relationship                           |
| ------------ | -------------------------- | -------------------------------------- |
| **AR01**     | Architecture Release 1.0   | Test layout preserves frozen contracts |
| **ENG01**    | Engineering Governance     | Implements ENG01 §13 test policy       |
| **ENG06**    | Quality Assurance          | Test results feed quality gates        |
| **ENG03**    | Package Architecture       | Per-package test requirements          |
| **DEV01**    | Monorepo Architecture §12  | Physical test paths                    |
| **TMX**      | TEST_MATRIX.md             | Component × test authority             |
| **ADR-0023** | Architecture tests tooling | `tests/architecture/` scaffold         |

---

## 17. Integration

| Document                                                                                                                            | Integration                               |
| ----------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| [Engineering Governance Architecture](ENGINEERING_GOVERNANCE_ARCHITECTURE.md)                                                       | Test policy — ENG01 §13                   |
| [Quality Assurance Architecture](QUALITY_ASSURANCE_ARCHITECTURE.md)                                                                 | Gate enforcement — ENG06                  |
| [Release Engineering Architecture](RELEASE_ENGINEERING_ARCHITECTURE.md)                                                             | Release-tier tests — ENG08                |
| [Security Architecture](SECURITY_ARCHITECTURE.md)                                                                                   | Security tests · sandbox — ENG09          |
| [Observability Architecture](OBSERVABILITY_ARCHITECTURE.md)                                                                         | Observability tests · SLI metrics — ENG10 |
| [Performance Engineering Architecture](PERFORMANCE_ENGINEERING_ARCHITECTURE.md)                                                     | Budget registry · BASELINE.json — ENG11   |
| [Developer Experience Architecture](DEVELOPER_EXPERIENCE_ARCHITECTURE.md)                                                           | Test scaffolds · make test — ENG12        |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                                   | Contract tests · package map — IMP01      |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                                     | Lifecycle · recovery tests — IMP02        |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Memory contract · consistency — IMP03     |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Graph · inference tests — IMP04           |
| [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                         | Classification · resolution tests — IMP05 |
| [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Composition · validation tests — IMP06    |
| [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                     | Planning · optimization tests — IMP07     |
| [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)         | Execution · recovery tests — IMP08        |
| [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | Coordination · load tests — IMP09         |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)       | Security · invoke tests — IMP10           |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                       | Recovery · lifecycle tests — IMP11        |
| [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | Flow · history tests — IMP12              |
| [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)   | Interaction · accessibility tests — IMP13 |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                                  | Execution playbook                        |
| [Test Matrix](../testing/TEST_MATRIX.md)                                                                                            | Component profiles — TMX                  |
| [Monorepo Architecture](../development/MONOREPO_ARCHITECTURE.md)                                                                    | Test layout §12                           |
| [Package Architecture](PACKAGE_ARCHITECTURE.md)                                                                                     | Per-package requirements — ENG03          |
| [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md)                                                         | Contract test source                      |
| [Quality Gates Registry](../governance/QUALITY_GATES_REGISTRY.md)                                                                   | QG-01–25                                  |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                 | #104                                      |

### Ownership matrix

| Topic                     | Owner                       |
| ------------------------- | --------------------------- |
| **Testing Architecture**  | **ENG07 (this doc)**        |
| **Testing Matrix (TMX)**  | Test Architect              |
| **pytest configuration**  | Platform Engineering        |
| **Platform test suites**  | Plugin teams · Runtime team |
| **Golden file approval**  | QA Lead + feature owner     |
| **Performance baselines** | Platform Engineering        |

---

## 18. Epilogue

Testes não são afterthought — são **primeira classe** da arquitectura.

Com ENG07, o PE AI Studio possui nove tipos normativos de teste, layout físico explícito, matriz Component × Test autoritativa e integração directa com quality gates — da unidade isolada ao golden master de release.

> _"A Testing Architecture estabelece o sistema oficial de tipos, layout e matriz de testes do PE AI Studio, assegurando que cada componente possui cobertura estruturada, rastreável e alinhada com os quality gates antes de merge e release."_

---

## Document History

| Version | Date       | Author                   | Changes                                        |
| ------- | ---------- | ------------------------ | ---------------------------------------------- |
| 1.0     | 2026-07-23 | Test Architect · QA Lead | Initial Testing Architecture — ENG07-PEAI-2026 |

**Retention:** Permanent — testing governance record.  
**Distribution:** All engineering; QA · Test Architect; audit on request.
