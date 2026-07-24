# PE AI Studio — Quality Gates Registry (Official)

## Document Control

| Field                     | Value                                                |
| ------------------------- | ---------------------------------------------------- |
| **Registry ID**           | QGR-PEAI-2026                                        |
| **Version**               | 1.0                                                  |
| **Status**                | **Active — Mandatory for all PR approvals**          |
| **Architecture Baseline** | v1.2 (frozen)                                        |
| **Owner**                 | Distinguished Engineer / VP Engineering              |
| **Last Reviewed**         | 2026-07-23                                           |
| **Audience**              | All engineers, reviewers, approvers, CI/CD, security |

**Autoridade:** **Nenhum Pull Request pode ser aprovado** sem satisfazer todos os gates aplicáveis deste registo. Complementa [ARCHITECTURE_QUALITY_GATES.md](../ARCHITECTURE_QUALITY_GATES.md), [CODE_REVIEW_PROCESS.md](CODE_REVIEW_PROCESS.md), [TESTING_STRATEGY.md](../testing/TESTING_STRATEGY.md).

**Legenda — Obrigatoriedade:**

| Código  | Significado                                          |
| ------- | ---------------------------------------------------- |
| **B**   | Blocking — falha impede merge                        |
| **R**   | Review — blocking humano no PR                       |
| **A**   | Advisory — warn; blocking em sprint close ou release |
| **P**   | Planned — activação futura (sprint indicado)         |
| **N/A** | Não aplicável ao diff                                |

---

## 1. Master Gate Index

| ID    | Gate                                         | Tier      | Obrig. | Activ.      |
| ----- | -------------------------------------------- | --------- | ------ | ----------- |
| QG-01 | [Arquitetura](#qg-01--arquitetura)           | Structure | B+R    | Now         |
| QG-02 | [DDD](#qg-02--ddd)                           | Domain    | R      | Now         |
| QG-03 | [SOLID](#qg-03--solid)                       | Design    | R      | Now         |
| QG-04 | [Hexagonal](#qg-04--hexagonal)               | Structure | B+R    | Now         |
| QG-05 | [Clean Code](#qg-05--clean-code)             | Code      | B+R    | Now         |
| QG-06 | [Complexidade](#qg-06--complexidade)         | Code      | R      | Now         |
| QG-07 | [Cobertura](#qg-07--cobertura)               | Test      | B→A    | S3→S14      |
| QG-08 | [Mutation Testing](#qg-08--mutation-testing) | Test      | A→B    | S14 nightly |
| QG-09 | [Performance](#qg-09--performance)           | NFR       | A→R    | S11         |
| QG-10 | [Memory](#qg-10--memory)                     | NFR       | A      | S11         |
| QG-11 | [Leaks](#qg-11--leaks)                       | NFR       | A→B    | S12         |
| QG-12 | [Security](#qg-12--security)                 | Security  | B+R    | S3+         |
| QG-13 | [OWASP](#qg-13--owasp)                       | Security  | B+R    | S5+         |
| QG-14 | [Prompt Injection](#qg-14--prompt-injection) | AI        | R→B    | S7+         |
| QG-15 | [RAG](#qg-15--rag)                           | AI        | A→B    | S8 nightly  |
| QG-16 | [AI Safety](#qg-16--ai-safety)               | AI        | R→B    | S7+         |
| QG-17 | [Observabilidade](#qg-17--observabilidade)   | Ops       | R      | S10+        |
| QG-18 | [Logs](#qg-18--logs)                         | Ops       | R      | S10+        |
| QG-19 | [Tracing](#qg-19--tracing)                   | Ops       | A→B    | S10→S11     |
| QG-20 | [Métricas](#qg-20--métricas)                 | Ops       | A→R    | S11         |
| QG-21 | [Lint](#qg-21--lint)                         | CI        | B      | Now         |
| QG-22 | [Formatting](#qg-22--formatting)             | CI        | B      | Now         |
| QG-23 | [Naming](#qg-23--naming)                     | Code      | R      | Now         |
| QG-24 | [Technical Debt](#qg-24--technical-debt)     | Process   | R      | Now         |
| QG-25 | [Documentação](#qg-25--documentação)         | Docs      | B→A    | S12         |

---

## 2. Gate Definitions

### QG-01 — Arquitetura

| Campo               | Definição                                                                                                                                                  |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Objetivo**        | Garantir conformidade com Architecture v1.2 — camadas, BC boundaries, forbidden paths, ADR traceability                                                    |
| **Ferramenta**      | import-linter · `tests/architecture/` (S14) · `scripts/check_architecture.py` · [CODE_REVIEW_CHECKLIST](templates/CODE_REVIEW_CHECKLIST.md) · ADR registry |
| **Critério**        | Dependências inward; scaffold BC válido; ADR Accepted para mudança estrutural; zero forbidden packages                                                     |
| **Limite**          | 0 violações import-linter; 0 forbidden paths; 100% arch PRs com ADR quando aplicável                                                                       |
| **Falha**           | Contract fail; `shared/contracts/` criado; merge arch sem ADR; layer violation                                                                             |
| **Correção**        | Mover código para camada correcta; criar/supersede ADR; fix imports; rerun `make import-lint` / `make architecture`                                        |
| **Obrigatoriedade** | **B** CI (import-lint) + **R** Architecture Reviewer em PRs estruturais                                                                                    |

---

### QG-02 — DDD

| Campo               | Definição                                                                                    |
| ------------------- | -------------------------------------------------------------------------------------------- |
| **Objetivo**        | Invariantes no domínio; agregados consistentes; linguagem ubíqua; eventos como facts         |
| **Ferramenta**      | pytest unit (domain) · [DOMAIN_EVENTS_CATALOG.md](../DOMAIN_EVENTS_CATALOG.md) · PR review   |
| **Critério**        | Regras de negócio no domain; VOs validados na construção; eventos past tense; payload mínimo |
| **Limite**          | 0 regras de negócio novas só na API/application; 100% eventos novos no catálogo              |
| **Falha**           | Invariante na router; entidade anémica; evento present tense; aggregate boundary violado     |
| **Correção**        | Refactor rule para domain method/VO; renomear evento per ADR-0029; add unit tests            |
| **Obrigatoriedade** | **R** — reviewer confirma; **B** se domain tests fail                                        |

---

### QG-03 — SOLID

| Campo               | Definição                                                                       |
| ------------------- | ------------------------------------------------------------------------------- |
| **Objetivo**        | SRP, OCP, LSP, ISP, DIP — código extensível via ports, não modificação cascata  |
| **Ferramenta**      | Code review · import-linter (DIP) · MyPy (interfaces)                           |
| **Critério**        | Use cases dependem de abstrações; ports pequenos; substituibilidade de adapters |
| **Limite**          | 0 God classes novas; 0 use case > 1 responsabilidade de negócio                 |
| **Falha**           | Concrete adapter injected sem port; interface gorda; LSP break em mock          |
| **Correção**        | Extract port; split use case; constructor injection via composition root        |
| **Obrigatoriedade** | **R** — checklist §2 SOLID                                                      |

---

### QG-04 — Hexagonal

| Campo               | Definição                                                                        |
| ------------------- | -------------------------------------------------------------------------------- |
| **Objetivo**        | Ports (driving/driven) separados de adapters; domain desconhece tecnologia       |
| **Ferramenta**      | import-linter · MyPy · grep/domain import audit · ADR-0027                       |
| **Critério**        | Ports em `domain/ports/`; adapters em `infrastructure/`; API traduz HTTP→command |
| **Limite**          | 0 imports infra/framework em domain/application                                  |
| **Falha**           | SQLAlchemy in domain; adapter in use case; port in application/ports/ (legacy)   |
| **Correção**        | Move port to domain; extract adapter; ACL for cross-BC                           |
| **Obrigatoriedade** | **B** import-linter + MyPy + **R** ports placement                               |

---

### QG-05 — Clean Code

| Campo               | Definição                                                                        |
| ------------------- | -------------------------------------------------------------------------------- |
| **Objetivo**        | Código legível, funções focadas, sem duplicação desnecessária, errors explícitos |
| **Ferramenta**      | Ruff · MyPy · code review                                                        |
| **Critério**        | Funções coesas; nomes revelam intent; no magic numbers; exceptions semânticas    |
| **Limite**          | Ruff zero errors; MyPy strict zero errors em `src/`                              |
| **Falha**           | Lint error; type error; cryptic names; deep nesting (>4)                         |
| **Correção**        | `make format`; fix types; rename; extract method                                 |
| **Obrigatoriedade** | **B** lint+typecheck + **R** readability                                         |

---

### QG-06 — Complexidade

| Campo               | Definição                                                                         |
| ------------------- | --------------------------------------------------------------------------------- |
| **Objetivo**        | Limitar complexidade ciclomática e tamanho de módulos — reviewability             |
| **Ferramenta**      | Ruff complexity rules (future) · radon (advisory) · code review                   |
| **Critério**        | Funções ~≤40 linhas; PR ≤400 linhas net preferido; CC ≤10 per function (advisory) |
| **Limite**          | CC >15 ou função >60 linhas requer justificação no PR                             |
| **Falha**           | Unreviewable PR; nested logic hell; 800-line file added                           |
| **Correção**        | Split PR; extract functions; early returns                                        |
| **Obrigatoriedade** | **R** — reviewer may block (R-21 scope creep)                                     |

---

### QG-07 — Cobertura

| Campo               | Definição                                                                              |
| ------------------- | -------------------------------------------------------------------------------------- |
| **Objetivo**        | Regressão segura — código novo coberto por testes                                      |
| **Ferramenta**      | pytest · pytest-cov · `[tool.coverage]` pyproject.toml                                 |
| **Critério**        | All tests pass; new domain/application code has tests; coverage thresholds met         |
| **Limite**          | **Now:** fail_under=0, review requires tests. **S14:** domain≥85%, app≥85%, global≥80% |
| **Falha**           | Test fail; new UC without test; coverage drop >5% in touched module                    |
| **Correção**        | Add unit/integration tests; fix regression; increase coverage before merge             |
| **Obrigatoriedade** | **B** test pass · **R** coverage on new code · **B** fail_under S14+                   |

**Comando:** `pytest --cov=src --cov-report=term-missing`

---

### QG-08 — Mutation Testing

| Campo               | Definição                                                                       |
| ------------------- | ------------------------------------------------------------------------------- |
| **Objetivo**        | Validar qualidade dos testes — mutantes no domain devem morrer                  |
| **Ferramenta**      | mutmut · pytest                                                                 |
| **Critério**        | Mutation score meets threshold on domain/application                            |
| **Limite**          | **S14 nightly:** domain ≥80%, application ≥70%. **PR:** advisory until baseline |
| **Falha**           | Survived mutants in critical domain rules without issue                         |
| **Correção**        | Add assertions on behavior; kill mutants or document accepted survivors         |
| **Obrigatoriedade** | **A** → **B** nightly S14; PR advisory S7–S13                                   |

**Comando:** `mutmut run --paths-to-mutate src/atlas/project_brain/domain`

---

### QG-09 — Performance

| Campo               | Definição                                                                        |
| ------------------- | -------------------------------------------------------------------------------- |
| **Objetivo**        | Detectar regressões de latência em hot paths antes de produção                   |
| **Ferramenta**      | pytest-benchmark · k6 (load) · ATAM scenarios                                    |
| **Critério**        | No regression >20% vs baseline on benchmarked paths                              |
| **Limite**          | API p95 read **<250ms** (S11+); extraction async never block HTTP >60s           |
| **Falha**           | Benchmark regression; N+1 query; sync LLM in request path                        |
| **Correção**        | Optimize query; eager load; move AI to queue; add index                          |
| **Obrigatoriedade** | **A** S3–S10 · **R** PRs touching persistence/API hot paths · **B** release S11+ |

---

### QG-10 — Memory

| Campo               | Definição                                                                       |
| ------------------- | ------------------------------------------------------------------------------- |
| **Objetivo**        | Evitar footprint excessivo — aggregates, caching, large payloads                |
| **Ferramenta**      | code review · pytest-memray (planned S11) · load tests                          |
| **Limite**          | API response <1MB default; no full aggregate graph in memory for list endpoints |
| **Falha**           | Loading unbounded collections; caching without eviction                         |
| **Correção**        | Pagination; projection DTOs; stream large data                                  |
| **Obrigatoriedade** | **A** · **R** on API/persistence PRs S8+                                        |

---

### QG-11 — Leaks

| Campo               | Definição                                                                      |
| ------------------- | ------------------------------------------------------------------------------ |
| **Objetivo**        | Zero resource leaks — DB sessions, connections, file handles, background tasks |
| **Ferramenta**      | pytest · context managers audit · review · memray (S12)                        |
| **Critério**        | Sessions closed; connections pooled; workers graceful shutdown                 |
| **Limite**          | 0 unclosed session in integration tests; 0 growth in repeated request test     |
| **Falha**           | Session leak; connection not returned; task orphaned                           |
| **Correção**        | `try/finally`; dependency scope fix; UoW context manager                       |
| **Obrigatoriedade** | **A** → **B** S12+ (workers/broker PRs)                                        |

---

### QG-12 — Security

| Campo               | Definição                                                                            |
| ------------------- | ------------------------------------------------------------------------------------ |
| **Objetivo**        | Baseline security — secrets, auth, input validation, fail-fast prod                  |
| **Ferramenta**      | pip-audit · bandit · pytest security tests · Security Reviewer                       |
| **Critério**        | No secrets in diff; SQL parametrized; auth on protected routes (S5+); prod fail-fast |
| **Limite**          | 0 critical/high CVE (pip-audit); 0 bandit high; 0 hardcoded secrets                  |
| **Falha**           | Secret committed; SQL concat; open endpoint post-S5; missing env guard               |
| **Correção**        | Rotate secret; parametrize query; add auth; env validation                           |
| **Obrigatoriedade** | **B** pip-audit S6+ · **R** Security Reviewer on auth/secrets PRs                    |

**Comandos:** `pip-audit` · `bandit -r src/` (nightly)

---

### QG-13 — OWASP

| Campo               | Definição                                                                        |
| ------------------- | -------------------------------------------------------------------------------- |
| **Objetivo**        | Mitigar OWASP Top 10 relevantes — injection, broken auth, SSRF, misconfiguration |
| **Ferramenta**      | bandit · OWASP checklist · auth integration tests · ZAP (pre-release)            |
| **Critério**        | A01 injection prevented; A07 auth enforced (S5+); A05 misconfig fail-fast        |
| **Limite**          | 0 open HIGH findings at release; IDOR tests pass on PB endpoints                 |
| **Falha**           | IDOR; mass assignment; verbose errors to client; CORS `*` prod                   |
| **Correção**        | Authorization check; DTO whitelist; error mapper; CORS config                    |
| **Obrigatoriedade** | **R** S5+ all API PRs · **B** pen test / checklist at v1.3, v2.0 release         |

| OWASP               | PE AI Studio control           |
| ------------------- | ------------------------------ |
| A01 Injection       | Param SQL; Pydantic validation |
| A02 Crypto          | TLS prod; secrets manager      |
| A03 Injection (LLM) | QG-14 Prompt Injection         |
| A07 Auth            | JWT S5+                        |
| A09 Logging         | QG-18 — no secrets in logs     |

---

### QG-14 — Prompt Injection

| Campo               | Definição                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------- |
| **Objetivo**        | Prevenir manipulação de prompts via input utilizador/documento                              |
| **Ferramenta**      | Prompt fixture tests · input sanitization · guardrail strings · `tests/ai/prompts/`         |
| **Critério**        | User content delimited; system prompt immutable; injection patterns rejected or neutralized |
| **Limite**          | 100% versioned prompts tested; 0 raw user string concatenated into system prompt            |
| **Falha**           | Direct `{user_input}` in system role; no delimiter; jailbreak success in eval               |
| **Correção**        | Structured messages; sandbox user content; output schema validation                         |
| **Obrigatoriedade** | **R** S7+ AI PRs · **B** S9+ prompt changes                                                 |

---

### QG-15 — RAG

| Campo               | Definição                                                                |
| ------------------- | ------------------------------------------------------------------------ |
| **Objetivo**        | Retrieval quality and safety — fixed eval set, citation traceability     |
| **Ferramenta**      | ragas/custom metrics · fixed corpus `tests/rag/fixtures/` · nightly eval |
| **Critério**        | precision@k ≥ threshold; citations present; no prod data in eval         |
| **Limite**          | Eval set ≥20 Q&A; precision@k regression <5% vs baseline                 |
| **Falha**           | Retrieval returns wrong scope; PII in chunks; eval flaky                 |
| **Correção**        | Tune chunking; filter metadata; version corpus                           |
| **Obrigatoriedade** | **A** nightly S8+ · **B** PRs changing chunking/retrieval S9+            |

---

### QG-16 — AI Safety

| Campo               | Definição                                                                               |
| ------------------- | --------------------------------------------------------------------------------------- |
| **Objetivo**        | Constitution alignment — AI assists never replaces; authorship preserved; cost caps     |
| **Ferramenta**      | AuthorshipGuard tests · prompt tests · cost ledger · human-in-loop gates                |
| **Critério**        | AI cannot set human authorship; high-risk outputs require review; daily cost cap        |
| **Limite**          | 100% AI flows pass AuthorshipGuard regression; REQUIRES_REVIEW on extracted constraints |
| **Falha**           | AI author accepted; auto-apply constraint without review; unbounded token use           |
| **Correção**        | Reject AI actor; add review gate; rate limit gateway                                    |
| **Obrigatoriedade** | **R** S7+ · **B** S8+ ingestion/intent PRs                                              |

---

### QG-17 — Observabilidade

| Campo               | Definição                                                                 |
| ------------------- | ------------------------------------------------------------------------- |
| **Objetivo**        | Sistema observável — logs, traces, metrics coerentes end-to-end           |
| **Ferramenta**      | OTel · structured logging · `tests/observability/` · dashboards           |
| **Critério**        | Request path instrumented; health/readiness accurate; no PII in telemetry |
| **Limite**          | New middleware/routes include observability hooks (S10+)                  |
| **Falha**           | Silent failure; no correlation; `/ready` lies                             |
| **Correção**        | Add middleware; fix probe; redact PII                                     |
| **Obrigatoriedade** | **R** S10+ infra/API PRs · **B** release S11                              |

---

### QG-18 — Logs

| Campo               | Definição                                                           |
| ------------------- | ------------------------------------------------------------------- |
| **Objetivo**        | Logs estruturados, níveis correctos, contexto suficiente para debug |
| **Ferramenta**      | structlog/logging · caplog tests · log review                       |
| **Critério**        | JSON logs prod; correlation_id; ERROR on failures; no secrets       |
| **Limite**          | 100% error paths log ERROR; 0 password/token in log fixtures        |
| **Falha**           | print() debug; swallow without log; PII in message                  |
| **Correção**        | Replace with logger; add context; redact fields                     |
| **Obrigatoriedade** | **R** · **B** observability tests S10+                              |

---

### QG-19 — Tracing

| Campo               | Definição                                                   |
| ------------------- | ----------------------------------------------------------- |
| **Objetivo**        | Distributed tracing — request → UC → DB → AI gateway        |
| **Ferramenta**      | OpenTelemetry · OTel test exporter · Jaeger/Tempo staging   |
| **Critério**        | Spans on HTTP, use case, DB, LLM calls; trace_id propagated |
| **Limite**          | Trace coverage **≥95%** requests (S11+)                     |
| **Falha**           | Broken parent context; missing spans on new path            |
| **Correção**        | Instrument middleware; pass context; fix span names         |
| **Obrigatoriedade** | **A** S10 · **B** S11+ release gate                         |

---

### QG-20 — Métricas

| Campo               | Definição                                                        |
| ------------------- | ---------------------------------------------------------------- |
| **Objetivo**        | Métricas operacionais — latency, errors, AI cost, event lag      |
| **Ferramenta**      | Prometheus client · Grafana dashboards · event lag metrics       |
| **Critério**        | RED metrics on API; AI token/cost counters; outbox lag gauge     |
| **Limite**          | Event dispatch lag p95 <5s staging (S12); API error rate visible |
| **Falha**           | No metric on new critical path; cardinality explosion            |
| **Correção**        | Add counters/histograms; label discipline                        |
| **Obrigatoriedade** | **A** S10 · **R** S11+ · **B** v2.0 release                      |

---

### QG-21 — Lint

| Campo               | Definição                                        |
| ------------------- | ------------------------------------------------ |
| **Objetivo**        | Enforce Python style, bug patterns, import order |
| **Ferramenta**      | Ruff (`ruff check`)                              |
| **Critério**        | Zero Ruff errors on `src/` and `tests/`          |
| **Limite**          | 0 errors; new `# noqa` requires PR justification |
| **Falha**           | Ruff check fail in CI                            |
| **Correção**        | Fix violations; `ruff check --fix` where safe    |
| **Obrigatoriedade** | **B** — every PR                                 |

**Comando:** `make lint`

---

### QG-22 — Formatting

| Campo               | Definição                                    |
| ------------------- | -------------------------------------------- |
| **Objetivo**        | Formato consistente — zero debates de estilo |
| **Ferramenta**      | Ruff format (`ruff format --check`)          |
| **Critério**        | 100% files formatted per Ruff config         |
| **Limite**          | 0 format diff in CI                          |
| **Falha**           | format-check fail                            |
| **Correção**        | `make format`                                |
| **Obrigatoriedade** | **B** — every PR                             |

**Comando:** `ruff format --check src tests`

---

### QG-23 — Naming

| Campo               | Definição                                                                 |
| ------------------- | ------------------------------------------------------------------------- |
| **Objetivo**        | Ubiquitous language; past tense events; branded IDs; conventional commits |
| **Ferramenta**      | Code review · Ruff ANN · DOMAIN_EVENTS_CATALOG · ADR-0029                 |
| **Critério**        | Domain names match PRD; events past tense; no cryptic abbreviations       |
| **Limite**          | 100% new events in catalog; commit messages conventional                  |
| **Falha**           | `CreateProject` event; raw str IDs; misleading module name                |
| **Correção**        | Rename per catalog; use branded types; amend commit message (pre-merge)   |
| **Obrigatoriedade** | **R** — reviewer blocks on ubiquitous language violations                 |

---

### QG-24 — Technical Debt

| Campo               | Definição                                                                 |
| ------------------- | ------------------------------------------------------------------------- |
| **Objetivo**        | Debt visível, tracked, não silencioso                                     |
| **Ferramenta**      | Code review · issue tracker · `# type: ignore` audit                      |
| **Critério**        | TODO/FIXME with issue link; no permanent ignore without ADR/issue         |
| **Limite**          | 0 new TODO without `#123`; max 2 new ignores per PR without justification |
| **Falha**           | "Fix later" silent; ignore proliferation; workaround undocumented         |
| **Correção**        | Create issue; fix properly; document workaround + expiry                  |
| **Obrigatoriedade** | **R** — Approver confirms debt tracked                                    |

---

### QG-25 — Documentação

| Campo               | Definição                                                          |
| ------------------- | ------------------------------------------------------------------ |
| **Objetivo**        | Anti-drift — docs/adr sync with code; metadata valid               |
| **Ferramenta**      | `make docs-check` · `scripts/check_documentation.py`               |
| **Critério**        | Tier-1 metadata valid; links intact; IMPLEMENTATION_VERSION sync   |
| **Limite**          | **Sprint close:** 0 warnings. **S12 CI:** 0 errors blocking        |
| **Falha**           | Broken link; missing ADR index entry; stale Implementation Version |
| **Correção**        | Update doc metadata; fix links; sync registry                      |
| **Obrigatoriedade** | **A** warn CI now · **B** sprint close · **B** CI S12+             |

**Comando:** `make docs-check`

---

## 3. Gate Activation Roadmap

| Sprint       | Gates activated blocking                                            |
| ------------ | ------------------------------------------------------------------- |
| **Now (S2)** | QG-01,04,05,21,22 + partial 07,12                                   |
| **S3**       | pip-audit warn (QG-12); postgres CI                                 |
| **S5**       | QG-13 OWASP review mandatory on API                                 |
| **S6**       | pip-audit **B**; auth tests **B**                                   |
| **S7–9**     | QG-14,16 **R**; QG-15 nightly                                       |
| **S10–11**   | QG-17–20; QG-09 performance baseline                                |
| **S12**      | QG-11 leaks **B** on workers                                        |
| **S14**      | QG-01 arch tests **B**; QG-07 fail_under **B**; QG-08 nightly **B** |
| **S15**      | All gates at full **B** for release                                 |

---

## 4. Pipeline de Aprovação de Pull Request

> **Regra:** Aprovação só é válida quando **todos os gates aplicáveis** estão verdes. Um único gate **B** vermelho bloqueia merge.

### 4.1 Fluxo

```mermaid
flowchart TD
    START([Author opens PR]) --> TPL{PR template complete?}
    TPL -->|No| FIXT[Complete template]
    FIXT --> TPL
    TPL -->|Yes| CI[Automated CI Gates]

    CI --> LINT[QG-21 Lint B]
    LINT --> FMT[QG-22 Format B]
    FMT --> TYP[QG-04/05 MyPy B]
    TYP --> TEST[QG-07 Tests B]
    TEST --> IMP[QG-01 Import-linter B]
    IMP --> COV{QG-07 Coverage R}
    COV --> DOCS{QG-25 Docs A/B}
    DOCS --> SEC{QG-12 pip-audit B}
    SEC --> ARCH{QG-01 Arch tests P/B}

    ARCH --> CIFAIL{Any B gate fail?}
    CIFAIL -->|Yes| CHANGES[Request Changes]
    CHANGES --> FIX[Author fixes]
    FIX --> CI

    CIFAIL -->|No| REV[Human Review Gates]
    REV --> DDD[QG-02 DDD R]
    DDD --> SOLID[QG-03 SOLID R]
    DDD --> HEX[QG-04 Hexagonal R]
    SOLID --> CC[QG-05/06 Clean Code R]
    HEX --> NAME[QG-23 Naming R]
    CC --> DEBT[QG-24 Tech Debt R]
    NAME --> DEBT

    DEBT --> SPECIAL{Special PR type?}
    SPECIAL -->|Arch| ADR[QG-01 ADR R + Arch Reviewer]
    SPECIAL -->|Security| OWASP[QG-13 Security Reviewer]
    SPECIAL -->|AI| AI[QG-14/15/16 AI Review]
    SPECIAL -->|Obs| OBS[QG-17–20 Ops R]
    SPECIAL -->|None| SKIP[Skip special]

    ADR --> CHECKLIST[CODE_REVIEW_CHECKLIST complete]
    OWASP --> CHECKLIST
    AI --> CHECKLIST
    OBS --> CHECKLIST
    SKIP --> CHECKLIST

    CHECKLIST --> PERF{QG-09/10/11 applicable?}
    PERF -->|Yes| PERFOK[Performance/Memory review]
    PERF -->|No| MUT{QG-08 advisory?}
    PERFOK --> MUT
    MUT --> APPROVE{All gates pass?}

    APPROVE -->|No| CHANGES
    APPROVE -->|Yes| SIGN[Approval template signed]
    SIGN --> MERGE[Squash merge to develop]
    MERGE --> DONE([Gate registry satisfied])
```

### 4.2 Checklist de Aprovação (Approver)

```markdown
## PR Approval Gate Verification

**PR:** #___ · **Approver:** @___

### Tier 1 — Automated (must be green)

- [ ] QG-21 Lint — `make lint`
- [ ] QG-22 Format — `ruff format --check`
- [ ] QG-05 MyPy strict — `make typecheck`
- [ ] QG-07 Tests — `make test` (0 fail)
- [ ] QG-01 Import-linter — `make import-lint`
- [ ] QG-12 pip-audit — 0 critical/high (if active)
- [ ] QG-25 docs-check — pass or N/A

### Tier 2 — Review (must be confirmed)

- [ ] QG-02 DDD — domain rules in domain
- [ ] QG-03 SOLID — ports/DIP respected
- [ ] QG-04 Hexagonal — adapters isolated
- [ ] QG-05/06 Clean Code + complexity OK
- [ ] QG-23 Naming — events, IDs, language
- [ ] QG-24 Tech debt — TODOs linked
- [ ] QG-01 ADR — present if arch PR

### Tier 3 — Conditional (if applicable)

- [ ] QG-13 OWASP — Security Reviewer
- [ ] QG-14/16 Prompt/AI Safety — AI PR
- [ ] QG-15 RAG — retrieval change
- [ ] QG-17–20 Observability — middleware/ops
- [ ] QG-09 Performance — hot path
- [ ] QG-07 Coverage — new code tested

### Tier 4 — Advisory (note in approval)

- [ ] QG-08 Mutation — nightly trend OK
- [ ] QG-10 Memory — no unbounded load

**VERDICT:** [ ] APPROVE FOR MERGE [ ] REQUEST CHANGES
```

### 4.3 Matriz PR Type → Gates

| PR type            | Mandatory gates (minimum)                  |
| ------------------ | ------------------------------------------ |
| **Docs only**      | QG-21,22,25,24                             |
| **Domain**         | Tier 1 + QG-02,03,04,07,23                 |
| **Infrastructure** | Tier 1 + QG-04,07,01 + postgres tests      |
| **API**            | Tier 1 + QG-02,13,23 + auth tests S5+      |
| **Architecture**   | All Tier 1–2 + ADR + Architecture Reviewer |
| **AI / Prompt**    | Tier 1–2 + QG-14,15,16 + Security optional |
| **Observability**  | Tier 1–2 + QG-17,18,19,20                  |
| **Release**        | All applicable + Release Gate              |

### 4.4 Comandos — Pre-Approval Bundle

```bash
# Author — before requesting review
make ci
make docs-check          # if docs/adr touched
pytest --cov=src         # if domain/application touched
pip-audit                  # if deps touched (S6+)

# Reviewer — verify
gh pr checks               # CI green
# Complete Approval Gate Verification checklist
```

### 4.5 Escalation & Bypass

| Situation               | Gate bypass             | Authority         | Follow-up                |
| ----------------------- | ----------------------- | ----------------- | ------------------------ |
| Hotfix production       | Tier 1 only temporarily | CTO               | Full gates in 24h PR     |
| CI infra outage         | Automated               | Eng Lead          | Local `make ci` evidence |
| False positive security | QG-12/13                | Security Champion | Document + fix scanner   |
| Any other               | **Forbidden**           | —                 | Fix root cause           |

---

## 5. Integration with Existing Docs

| Document                                                          | Relationship                          |
| ----------------------------------------------------------------- | ------------------------------------- |
| [ARCHITECTURE_QUALITY_GATES.md](../ARCHITECTURE_QUALITY_GATES.md) | Tier-1 gate system (ADR, CI, Release) |
| [CODE_REVIEW_PROCESS.md](CODE_REVIEW_PROCESS.md)                  | Human review process                  |
| [TESTING_STRATEGY.md](../testing/TESTING_STRATEGY.md)             | Test types per gate                   |
| [ENGINEERING_MANUAL.md](../ENGINEERING_MANUAL.md)                 | Daily workflow                        |
| [MASTER_PROGRAM.md](../MASTER_PROGRAM.md)                         | Gate activation sprint                |

---

## 6. Document History

| Version | Date       | Changes                                          |
| ------- | ---------- | ------------------------------------------------ |
| 1.0     | 2026-07-23 | Official registry — 25 gates + approval pipeline |
