# EDR-0001: Adoção do OpenTelemetry SDK e OTLP Exporter

## Metadata

| Field                | Value                                                                               |
| -------------------- | ----------------------------------------------------------------------------------- |
| **EDR ID**           | EDR-0001                                                                            |
| **Título**           | Adoção do OpenTelemetry SDK e OTLP Exporter                                         |
| **Status**           | Approved                                                                            |
| **Tipo**             | Observabilidade                                                                     |
| **Data**             | 2026-07-23                                                                          |
| **Sprint**           | Sprint 10 (v1.5.0 Insight)                                                          |
| **Owner**            | Platform / SRE Lead                                                                 |
| **Autores**          | Platform Engineer                                                                   |
| **Revisores**        | Tech Lead · Chief Architect                                                         |
| **ADR relacionados** | ADR-0035 (Observability Strategy) · ADR-0036 (Tracing Standard) — planned Sprint 10 |

---

## Contexto

Sprint 10 introduz observabilidade operacional conforme Master Engineering Program. ADR-0035/0036 (planned) mandatam tracing e structured logging a nível de plataforma. A equipa precisa escolher SDK concreto, exporter, propagators e config bootstrap compatível com FastAPI + SQLAlchemy sync stack actual.

Estado actual: logging básico Python stdlib; zero distributed tracing; KPI-09 trace coverage 0%.

---

## Problema

Sem SDK standardizado:

- Impossível atingir SLO-06 (trace coverage ≥95%)
- Spans inconsistentes entre use cases e AI gateway
- Vendor lock-in se cada módulo instrumentar diferente
- Staging/prod não exportam para backend comum

---

## Alternativas avaliadas

| #   | Alternativa                              | Prós                                               | Contras                                   | Descartada?   |
| --- | ---------------------------------------- | -------------------------------------------------- | ----------------------------------------- | ------------- |
| A   | **OpenTelemetry Python SDK + OTLP/gRPC** | Vendor-neutral; CNCF; FastAPI auto-instrumentation | Curva aprendizado; deps extras            | **Escolhida** |
| B   | Datadog APM agent direct                 | Dashboards prontos                                 | Vendor lock-in; custo; agent sidecar      | Sim           |
| C   | OpenTracing + Jaeger client (legacy)     | Familiar                                           | Deprecated ecosystem; OTel migration cost | Sim           |
| D   | Custom correlation_id only (status quo)  | Zero deps                                          | Não cumpre ADR tracing; no span hierarchy | Sim           |

---

## Critérios de decisão

| Critério            | Peso  | Descrição                          |
| ------------------- | ----- | ---------------------------------- |
| ADR compliance      | Alta  | Alinhado ADR-0035/0036             |
| Vendor neutrality   | Alta  | Export OTLP para Grafana/Jaeger/DD |
| FastAPI integration | Alta  | Middleware + auto HTTP spans       |
| Sync stack compat   | Média | SQLAlchemy sync hoje               |
| Team familiarity    | Média | Documentação e comunidade          |
| CI testability      | Média | InMemorySpanExporter em tests      |

---

## Decisão

1. Adoptar **OpenTelemetry Python SDK** `>=1.24.0`.
2. Exporter default: **OTLP over HTTP** (`opentelemetry-exporter-otlp-proto-http`) — gRPC opcional prod.
3. Auto-instrumentation: `opentelemetry-instrumentation-fastapi`, `opentelemetry-instrumentation-sqlalchemy`.
4. Propagator: **W3C TraceContext** (`traceparent` header).
5. Resource attributes: `service.name=pe-ai-studio`, `deployment.environment=${PE_ENV}`.
6. Sampling: **ParentBased(TraceIdRatioBased(1.0))** staging; **0.1** prod inicial (ajustável via env `OTEL_TRACES_SAMPLER_ARG`).
7. Manual spans: `@traced_use_case` decorator em application layer (presentation/infrastructure only).

---

## Justificativa

OpenTelemetry é o standard CNCF adoptado por ADR-0035. OTLP HTTP simplifica deploy (no gRPC sidecar). Auto-instrumentation cobre 80% HTTP/DB paths; decorator cobre use cases. InMemorySpanExporter permite contract tests observability (TEST_MATRIX C-39).

---

## Trade-offs

| Ganho                 | Custo                            |
| --------------------- | -------------------------------- |
| Trace coverage KPI-09 | +4 deps OTel                     |
| Vendor-neutral export | Config bootstrap complexity      |
| Standard span naming  | Learning curve equipa            |
| CI testable traces    | Overhead ~2-5ms p95 (acceptable) |

---

## Riscos

| Risco                           | Probabilidade | Impacto | Mitigação                                       |
| ------------------------------- | ------------- | ------- | ----------------------------------------------- |
| Over-instrumentation noise      | Média         | Médio   | Sampling prod 10%; span naming guide            |
| PII in span attributes          | Baixa         | Alto    | Denylist attributes; review checklist           |
| Exporter failure blocks startup | Baixa         | Alto    | Fail-open: log warning, continue without export |

---

## Impactos

| Área          | Impacto                                                                      |
| ------------- | ---------------------------------------------------------------------------- |
| **Código**    | `shared/observability/`, `presentation/middleware/otel.py`, `pyproject.toml` |
| **CI/CD**     | OTel env vars in CI; span assertion tests                                    |
| **Operações** | OTLP endpoint staging; Grafana Tempo/Jaeger                                  |
| **Equipa**    | 2h OTel workshop Sprint 10 Day 1                                             |
| **Custos**    | OTLP collector self-hosted ~€0 staging; managed optional prod                |

---

## Arquivos afetados

```
pyproject.toml
src/shared/observability/
src/atlas/project_brain/api/middleware/otel.py
src/atlas/project_brain/api/dependencies.py
tests/integration/test_tracing.py
DEVELOPMENT.md
.github/workflows/ci.yml
```

---

## Dependências

| Dependência                | Tipo     | Estado      |
| -------------------------- | -------- | ----------- |
| ADR-0035 Accepted          | Blocking | Planned S10 |
| ADR-0036 Accepted          | Blocking | Planned S10 |
| `/ready` probe (Sprint 10) | Soft     | Planned     |
| OTLP collector staging     | Soft     | Planned     |

---

## Plano de implementação

| Step | Acção                                      | Owner     | Sprint    |
| ---- | ------------------------------------------ | --------- | --------- |
| 1    | Accept ADR-0035/0036                       | Architect | S10 T10.1 |
| 2    | Add OTel deps + bootstrap module           | Platform  | S10 T10.2 |
| 3    | FastAPI middleware + SQLAlchemy instrument | Platform  | S10 T10.2 |
| 4    | Span per use case decorator                | Backend   | S10 T10.3 |
| 5    | Integration tests trace propagation        | QA        | S10 T10.3 |
| 6    | DEVELOPMENT.md + env vars doc              | Platform  | S10 T10.6 |

---

## Plano de rollback

| Cenário               | Acção                                   | Tempo estimado |
| --------------------- | --------------------------------------- | -------------- |
| OTel crash loop       | `PE_OTEL_ENABLED=false` env kill switch | 5 min          |
| p95 regression >10%   | Disable SQLAlchemy instrumentation only | 15 min         |
| Staging exporter down | Fail-open (already default)             | 0 min          |

---

## Métricas

| Métrica                  | Baseline | Target pós-implementação |
| ------------------------ | -------- | ------------------------ |
| Trace coverage (KPI-09)  | 0%       | ≥95%                     |
| Span export success rate | N/A      | ≥99.5%                   |
| OTel overhead p95        | N/A      | <5ms                     |

---

## KPIs impactados

| KPI ID | Impacto esperado               |
| ------ | ------------------------------ |
| KPI-09 | ↑ 0% → ≥95% trace coverage     |
| KPI-08 | Neutral — monitor p95          |
| KPI-07 | ↑ Production readiness +15 pts |

---

## Links

| Tipo             | URL / Path                                                               |
| ---------------- | ------------------------------------------------------------------------ |
| **ADR**          | ADR-0035 · ADR-0036 (planned)                                            |
| **Issue**        | Sprint 10 E10.1                                                          |
| **Pull Request** | TBD — S10                                                                |
| **Documentação** | [ATAM_ARCHITECTURE_SCENARIOS.md](../docs/ATAM_ARCHITECTURE_SCENARIOS.md) |

---

## Histórico

| Data       | Autor             | Alteração                                   |
| ---------- | ----------------- | ------------------------------------------- |
| 2026-07-23 | Platform Engineer | Created — Status: Proposed                  |
| 2026-07-23 | Tech Lead         | Approved — pending ADR-0035/0036 acceptance |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada (DEVELOPMENT.md, runbooks)
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index `edr/README.md` actualizado
