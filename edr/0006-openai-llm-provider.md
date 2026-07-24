# EDR-0006: OpenAI como Provider LLM Inicial com Retry httpx

## Metadata

| Field                | Value                                                                |
| -------------------- | -------------------------------------------------------------------- |
| **EDR ID**           | EDR-0006                                                             |
| **Título**           | OpenAI como Provider LLM Inicial com Retry httpx                     |
| **Status**           | Approved                                                             |
| **Tipo**             | IA                                                                   |
| **Data**             | 2026-07-23                                                           |
| **Sprint**           | Sprint 7 (v1.4.0 Cognition)                                          |
| **Owner**            | AI Lead                                                              |
| **Autores**          | AI Engineer                                                          |
| **Revisores**        | Tech Lead · Security Champion                                        |
| **ADR relacionados** | [ADR-0014](../adr/0014-ai-gateway-isolation.md) · ADR-0033 (planned) |

---

## Contexto

[ADR-0014](../adr/0014-ai-gateway-isolation.md) isolates all LLM calls in AI Gateway with swappable provider port. Sprint 7 implements gateway core. Team must select initial provider SDK, default models, retry policy, and timeout configuration.

---

## Problema

- No provider selected → blocks KnowledgeExtractor, IntentDecomposer ports
- Direct httpx vs official SDK trade-off
- Retry storms on 429 can amplify cost and bans
- Tests must not call live API in CI

---

## Alternativas avaliadas

| #   | Alternativa                                  | Prós                            | Contras                             | Descartada?       |
| --- | -------------------------------------------- | ------------------------------- | ----------------------------------- | ----------------- |
| A   | **openai Python SDK v1.x + httpx transport** | Official; typed; retry built-in | Vendor lock initial                 | **Escolhida**     |
| B   | Raw httpx to REST API                        | Minimal deps                    | Manual retry; schema drift          | Sim               |
| C   | LiteLLM proxy                                | Multi-provider                  | Extra hop; ops complexity           | Sim (v2.1)        |
| D   | Azure OpenAI first                           | Enterprise                      | Different endpoint; pilot not Azure | Sim               |
| E   | Local Ollama dev                             | Free local                      | Not prod parity; GPU ops            | Dev-only fallback |

---

## Critérios de decisão

| Critério                 | Peso  | Descrição                   |
| ------------------------ | ----- | --------------------------- |
| ADR-0014 port compliance | Alta  | Implements `CompletionPort` |
| Testability (mock)       | Alta  | No live API in CI           |
| Retry/idempotency        | Alta  | Exponential backoff 429/503 |
| Cost predictability      | Média | Default cheap model         |
| Constitution AI assists  | Alta  | Outputs as suggestions only |

---

## Decisão

1. Provider: **`openai>=1.30.0`** official SDK.
2. Default completion model: **`gpt-4o-mini`** — cost/quality balance pilot.
3. Default structured output: **`response_format=json_object`** when port requires JSON.
4. HTTP client: inject **`httpx.Client(timeout=30.0)`** — shared with tests mock.
5. Retry policy: **max 3 retries**, exponential backoff base 1s, max 8s — **only** 429, 503, connect timeout.
6. **No retry** on 400/401 — fail fast.
7. Env: `OPENAI_API_KEY` required prod; missing → fail-fast at gateway bootstrap.
8. Tests: **`MockCompletionPort`** — zero network in CI per TESTING_STRATEGY.
9. Cost logging: log `model`, `prompt_tokens`, `completion_tokens` structured per request.

---

## Justificativa

OpenAI SDK v1 is maintained, supports httpx injection for testing, and aligns with Bible Ch.22 initial provider. gpt-4o-mini meets pilot cost constraints. Retry policy prevents transient failures without infinite loops.

---

## Trade-offs

| Ganho                       | Custo                           |
| --------------------------- | ------------------------------- |
| Fast Sprint 7 delivery      | OpenAI vendor dependency        |
| Mockable tests              | SDK major version churn         |
| Structured logging for cost | Token logging PII review needed |

---

## Riscos

| Risco               | Probabilidade | Impacto | Mitigação                              |
| ------------------- | ------------- | ------- | -------------------------------------- |
| API key leak        | Baixa         | Crítico | Secret manager; never log key          |
| 429 rate limit prod | Média         | Alto    | EDR-0003 Redis rate limit; backoff     |
| Model deprecation   | Média         | Médio   | Env override `OPENAI_COMPLETION_MODEL` |
| Cost overrun pilot  | Média         | Médio   | Per-actor limits; alerts S11           |

---

## Impactos

| Área          | Impacto                                       |
| ------------- | --------------------------------------------- |
| **Código**    | `ai_gateway/infrastructure/providers/openai/` |
| **CI/CD**     | Mock only — no OPENAI_API_KEY in CI           |
| **Operações** | Key rotation runbook                          |
| **Custos**    | Est. €50–200/mo pilot                         |

---

## Arquivos afetados

```
ai_gateway/infrastructure/providers/openai/openai_completion_adapter.py
ai_gateway/domain/ports/completion_port.py
ai_gateway/infrastructure/providers/openai/config.py
tests/unit/ai_gateway/providers/test_openai_completion_adapter.py
DEVELOPMENT.md  # OPENAI_API_KEY section
.env.example
```

---

## Dependências

| Dependência                | Tipo     | Estado     |
| -------------------------- | -------- | ---------- |
| ADR-0014 Accepted          | Blocking | Done       |
| ADR-0033 Accept            | Blocking | Planned S7 |
| import-linter AI isolation | Blocking | S7 T7.6    |

---

## Plano de implementação

| Step | Acção                    | Owner       | Sprint  |
| ---- | ------------------------ | ----------- | ------- |
| 1    | CompletionPort interface | AI Lead     | S7 T7.2 |
| 2    | OpenAI adapter + retry   | AI Engineer | S7 T7.3 |
| 3    | Mock port for tests      | AI Engineer | S7 T7.5 |
| 4    | Env docs + fail-fast     | Platform    | S7 T7.7 |
| 5    | import-linter verify     | Architect   | S7 T7.6 |

---

## Plano de rollback

| Cenário             | Acção                                 | Tempo estimado |
| ------------------- | ------------------------------------- | -------------- |
| OpenAI outage       | Fallback chain S11 (EDR future)       | N/A S7         |
| Switch provider     | New adapter implements CompletionPort | 2–3 days       |
| Disable AI features | `PE_AI_ENABLED=false` kill switch     | 5 min          |

---

## Métricas

| Métrica                | Baseline | Target pós-implementação |
| ---------------------- | -------- | ------------------------ |
| AI gateway unit tests  | 0        | ≥20 mocked               |
| Live API calls in CI   | N/A      | **0**                    |
| Completion p95 latency | N/A      | <5s (excl. OpenAI)       |

---

## KPIs impactados

| KPI ID | Impacto esperado         |
| ------ | ------------------------ |
| KPI-06 | ↑ AI readiness ≥55 S9    |
| KPI-05 | Neutral — no auth change |
| KPI-01 | ↑ gateway tests          |

---

## Links

| Tipo             | URL / Path                                      |
| ---------------- | ----------------------------------------------- |
| **ADR**          | [ADR-0014](../adr/0014-ai-gateway-isolation.md) |
| **Issue**        | Sprint 7 T7.3                                   |
| **Pull Request** | TBD — S7                                        |

---

## Histórico

| Data       | Autor                | Alteração                  |
| ---------- | -------------------- | -------------------------- |
| 2026-07-23 | AI Engineer          | Created — Status: Proposed |
| 2026-07-23 | Tech Lead + Security | Approved                   |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index actualizado
