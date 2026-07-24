# Sprint 11 — Development Factory

## Metadados

| Campo        | Valor                  |
| ------------ | ---------------------- |
| Sprint ID    | MEP-S11                |
| MIP Sprint   | 11                     |
| Exec Sprint  | EXEC-S5 (parte 2)      |
| Release alvo | **v1.5.0 Insight**     |
| Duração      | 2 semanas              |
| Gate         | **G4 Observability**   |
| Tests target | ≥260                   |
| Owner        | Platform/SRE + AI Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

**AI Gateway metrics**; fallback router; event bus metrics; Design Critic scaffold; load test baseline; tag **v1.5.0**.

## Arquitetura afetada

| Camada                  | Mudança                                                    |
| ----------------------- | ---------------------------------------------------------- |
| ai_gateway/             | OTel spans: tokens, cost, latency; Fallback Router         |
| Infrastructure          | Event dispatch lag metrics; Prometheus endpoint (optional) |
| platform/design_critic/ | Domain scaffold (1 dimension); CritiquePublished event     |
| DevOps                  | Grafana/dashboard JSON export; staging deployment          |
| CI                      | Golden eval pipeline for prompts (nightly)                 |

## Épicos

| ID    | Épico                  | Owner        |
| ----- | ---------------------- | ------------ |
| E11.1 | AI telemetry           | AI Lead      |
| E11.2 | Fallback router        | AI Lead      |
| E11.3 | Event metrics          | Platform/SRE |
| E11.4 | Design Critic scaffold | Backend      |
| E11.5 | Release v1.5.0         | Eng Lead     |

## Features

| ID    | Feature                                         |
| ----- | ----------------------------------------------- |
| F11.1 | AI spans: tokens, cost, latency                 |
| F11.2 | Fallback Router (OpenAI → Anthropic/OpenRouter) |
| F11.3 | Event dispatch lag metrics                      |
| F11.4 | Design Critic domain scaffold (1 dimension)     |
| F11.5 | Golden eval pipeline for prompts (CI nightly)   |
| F11.6 | Grafana/dashboard JSON export                   |
| F11.7 | SPRINT_11_VALIDATION.md + tag v1.5.0            |

## User Stories

| ID     | Story                                                   | SP  |
| ------ | ------------------------------------------------------- | --- |
| US11.1 | Como operador, vejo custo AI por studio em dashboard.   | 8   |
| US11.2 | Como platform, failover automático quando provider 429. | 8   |

## Tasks

| ID    | Task                                        | P   |
| ----- | ------------------------------------------- | --- |
| T11.1 | Instrument ai_gateway with OTel             | P0  |
| T11.2 | Fallback chain implementation               | P0  |
| T11.3 | Prometheus metrics endpoint (optional)      | P1  |
| T11.4 | DC domain: CritiquePublished event scaffold | P0  |
| T11.5 | Load test baseline ATAM-LAT-001             | P0  |
| T11.6 | Performance re-audit target ≥45             | P0  |
| T11.7 | Sprint validation + release v1.5.0          | P0  |

## Dependências

| Upstream                    | Status      |
| --------------------------- | ----------- |
| Sprint 10 OTel              | ✅ Required |
| Secondary provider API keys | ⏳          |
| Staging deployment target   | ⏳          |

## Arquivos envolvidos

```
src/ai_gateway/infrastructure/telemetry/
src/ai_gateway/application/fallback_router.py
src/atlas/project_brain/infrastructure/events/metrics.py
src/platform/design_critic/domain/
dashboards/grafana/ai_cost.json
tests/integration/ai_gateway/test_fallback_drill.py
tests/load/atam_lat_001.py
docs/validation/SPRINT_11_VALIDATION.md
```

## Componentes

| Componente           | Camada                        | Ação   |
| -------------------- | ----------------------------- | ------ |
| AiGatewayTelemetry   | ai_gateway/infrastructure     | Create |
| FallbackRouter       | ai_gateway/application        | Create |
| EventMetrics         | infrastructure/events         | Create |
| DesignCriticScaffold | platform/design_critic/domain | Create |
| PrometheusExporter   | api/middleware                | Create |

## DDD envolvidos

- **BC:** design_critic scaffold — CritiquePublished event only
- **Metrics:** AI tokens/cost/latency at gateway boundary
- **Fallback:** OpenAI → Anthropic/OpenRouter chain
- **No domain changes** to existing BCs

## Eventos

| Evento              | Acção Sprint 11                       |
| ------------------- | ------------------------------------- |
| All dispatch events | Lag metrics recorded                  |
| CritiquePublished   | Design Critic scaffold event          |
| **Target**          | Event Health ≥80; trace coverage ≥95% |

## Testes

| Tipo        | Escopo                                | Gate         |
| ----------- | ------------------------------------- | ------------ |
| Integration | Fallback mock drill ≥90% success      | PR blocking  |
| Load        | Baseline k6/locust smoke ATAM-LAT-001 | Sprint close |
| Regression  | ≥260 tests                            | CI blocking  |
| **Target**  | API p95 read <250ms (small aggregate) | Sprint close |

## Code Review

- **Tipo PR:** Platform + AI + Release
- **Reviewers:** 1 Backend + 1 **AI Lead** + 1 **Platform/SRE**
- **Blockers:** Missing fallback drill; no AI cost metrics; load test not run

## Observabilidade

- AI spans: tokens, cost, latency per call
- Event dispatch lag metrics
- Grafana dashboard: AI cost per studio
- Trace coverage ≥95% requests
- KPI-O04 measurable

## Rollback

| Cenário                | Acção                     |
| ---------------------- | ------------------------- |
| Fallback chain failure | Manual provider switch    |
| Load test regression   | Performance hotfix branch |
| v1.5.0 bad tag         | Forward fix v1.5.1        |

## Definition of Ready

- [ ] Sprint 10 DoD complete
- [ ] Secondary provider API keys provisioned
- [ ] Staging deployment successful (manual prep)

## Definition of Done

- [ ] Tag **v1.5.0**
- [ ] API p95 read measured <250ms (small aggregate)
- [ ] AI fallback drill ≥90% success
- [ ] Trace coverage ≥95% requests
- [ ] Staging deployment successful (manual)
- [ ] KPI-O04 measurable

## Definition of Tested

- [ ] Integration: fallback mock drill
- [ ] Load: baseline k6/locust smoke
- [ ] Regression: ≥260 tests
- [ ] ai_gateway/ ≥82% coverage
- [ ] Performance re-audit ≥45

## Definition of Released

- [ ] `release/v1.5.0` merged to main
- [ ] Annotated tag `v1.5.0`
- [ ] Release notes + CHANGELOG
- [ ] Staging operations live
- [ ] Back-merge to develop

## Critérios para fechar a Sprint

1. Gate G4 passed (OTel live; p95 measured; trace ≥95%)
2. Tag on main
3. Milestone M5 complete
4. Production prep for Sprint 12
5. Broker infra provisioning kickoff
