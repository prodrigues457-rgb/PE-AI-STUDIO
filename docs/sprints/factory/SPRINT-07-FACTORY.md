# Sprint 7 — Development Factory

## Metadados

| Campo        | Valor                  |
| ------------ | ---------------------- |
| Sprint ID    | MEP-S7                 |
| MIP Sprint   | 7                      |
| Exec Sprint  | EXEC-S4 (parte 1)      |
| Release alvo | v1.4.0 (1/3)           |
| Duração      | 2 semanas              |
| Gate         | G3 prep                |
| Tests target | ≥200                   |
| Owner        | AI Lead + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Implementar núcleo **ai_gateway** (provider, prompts, router); ADR-0033; **zero** pipeline ingestão ainda — queue-only rule enforced.

## Arquitetura afetada

| Camada         | Mudança                                                              |
| -------------- | -------------------------------------------------------------------- |
| ai_gateway/    | New BC: domain ports, application services, infrastructure providers |
| Domain ports   | LLMCompletionPort, EmbeddingPort                                     |
| Infrastructure | OpenAI adapter (only location for OpenAI SDK)                        |
| Application    | PromptManager, ModelRouter (single provider v1)                      |
| ADRs           | 0033 Accepted (LLM provider contract)                                |
| CI             | import-linter: no ai_gateway in atlas.domain                         |

## Épicos

| ID   | Épico                      | Owner     |
| ---- | -------------------------- | --------- |
| E7.1 | AI Gateway core            | AI Lead   |
| E7.2 | Provider abstraction       | AI Lead   |
| E7.3 | Prompt Manager v1          | Backend   |
| E7.4 | Import-linter AI contracts | Architect |

## Features

| ID   | Feature                                       |
| ---- | --------------------------------------------- |
| F7.1 | ADR-0033 LLM provider contract                |
| F7.2 | LLMCompletionPort + OpenAI adapter            |
| F7.3 | EmbeddingPort + OpenAI adapter                |
| F7.4 | PromptManager (versioned prompts file/config) |
| F7.5 | ModelRouter (single provider v1)              |
| F7.6 | Gateway integration tests (mock provider)     |
| F7.7 | Cost ledger stub (token counting)             |

## User Stories

| ID    | Story                                               | SP  |
| ----- | --------------------------------------------------- | --- |
| US7.1 | Como platform, chamo LLM apenas via ai_gateway.     | 8   |
| US7.2 | Como ML eng, versiono prompts sem deploy de código. | 5   |
| US7.3 | Como arquitecto, domain não importa OpenAI SDK.     | 8   |

## Tasks

| ID   | Task                                                | P   |
| ---- | --------------------------------------------------- | --- |
| T7.1 | ADR-0033 Accept                                     | P0  |
| T7.2 | ai_gateway/domain/ports/ — completion, embedding    | P0  |
| T7.3 | ai_gateway/infrastructure/providers/openai/         | P0  |
| T7.4 | ai_gateway/application/prompt_manager.py            | P0  |
| T7.5 | Unit tests with mocked HTTP                         | P0  |
| T7.6 | Import-linter: verify no ai_gateway in atlas.domain | P0  |
| T7.7 | Document env: OPENAI_API_KEY, rate limits           | P1  |

## Dependências

| Upstream                          | Status      |
| --------------------------------- | ----------- |
| v1.3.0 auth (AI calls need actor) | ✅ Required |
| ADR-0014 AI isolation             | ✅ Accepted |
| OpenAI account + budget cap       | ⏳          |

## Arquivos envolvidos

```
adr/0033-llm-provider-contract.md
src/ai_gateway/domain/ports/llm_completion_port.py
src/ai_gateway/domain/ports/embedding_port.py
src/ai_gateway/infrastructure/providers/openai/
src/ai_gateway/application/prompt_manager.py
src/ai_gateway/application/model_router.py
tests/unit/ai_gateway/test_*.py
tests/integration/ai_gateway/test_gateway_smoke.py
```

## Componentes

| Componente              | Camada                    | Ação   |
| ----------------------- | ------------------------- | ------ |
| LLMCompletionPort       | ai_gateway/domain/ports   | Create |
| EmbeddingPort           | ai_gateway/domain/ports   | Create |
| OpenAICompletionAdapter | ai_gateway/infrastructure | Create |
| OpenAIEmbeddingAdapter  | ai_gateway/infrastructure | Create |
| PromptManager           | ai_gateway/application    | Create |
| ModelRouter             | ai_gateway/application    | Create |
| CostLedgerStub          | ai_gateway/application    | Create |

## DDD envolvidos

- **BC:** ai_gateway — isolated from atlas domain
- **Ports:** LLMCompletionPort, EmbeddingPort
- **Invariantes:** Zero OpenAI SDK outside ai_gateway/infrastructure/
- **Rule:** No AI in domain; async gateway only (ADR-0014)
- **Actor context:** AI calls require authenticated actor from v1.3

## Eventos

| Evento        | Acção Sprint 7                                  |
| ------------- | ----------------------------------------------- |
| N/A           | No domain events — gateway is infrastructure BC |
| Cost ledger   | Token counting stub only                        |
| **Ingestion** | ❌ Not in scope — Sprint 8                      |

## Testes

| Tipo        | Escopo                             | Gate         |
| ----------- | ---------------------------------- | ------------ |
| Unit        | Provider mock, prompt manager      | PR blocking  |
| Contract    | import-linter ai_gateway isolation | CI blocking  |
| Integration | Gateway smoke with mock provider   | PR           |
| **Target**  | ≥200 tests, 0 fail                 | Sprint close |

## Code Review

- **Tipo PR:** Architecture + AI Feature
- **Reviewers:** 1 Backend + 1 **AI Lead** + **Architecture Reviewer** (mandatory)
- **Blockers:** OpenAI SDK outside ai_gateway; AI in domain layer; missing ADR-0033

## Observabilidade

- Log LLM calls at INFO (model, tokens, latency — no prompt content)
- Log provider errors at ERROR
- Cost ledger stub: token count per call

## Rollback

| Cenário         | Acção                                      |
| --------------- | ------------------------------------------ |
| API key leakage | Rotate keys; secrets via env only          |
| Provider outage | Gateway returns graceful error; no cascade |
| Vendor lock-in  | Port abstraction per ADR-0033 preserved    |

## Definition of Ready

- [ ] v1.3.0 tagged
- [ ] OpenAI account + budget cap configured
- [ ] ADR-0033 draft reviewed
- [ ] AI Lead assigned

## Definition of Done

- [ ] ADR-0033 **Accepted** merged
- [ ] Gateway core merged; no production ingestion yet
- [ ] Completion + embedding ports callable from application layer
- [ ] Zero OpenAI SDK outside ai_gateway/infrastructure/
- [ ] AI Readiness design portion ≥65

## Definition of Tested

- [ ] Unit: provider mock, prompt manager
- [ ] Contract: import-linter ai_gateway isolation
- [ ] ai_gateway/ ≥80% coverage
- [ ] ≥200 tests

## Definition of Released

**N/A** — partial release v1.4 (no tag). Release criteria deferred to Sprint 9.

## Critérios para fechar a Sprint

1. Sprint goal demo: LLM completion via gateway (mock provider)
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 8 backlog groomed (KM BC + ingestion)
6. AI Lead sign-off on ADR-0033
