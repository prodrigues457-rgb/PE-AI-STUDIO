# Plano de Evolução da Plataforma — PE AI Studio

## Metadados do Documento

| Campo                | Valor                                             |
| -------------------- | ------------------------------------------------- |
| **Versão**           | 1.0                                               |
| **Status**           | Activo                                            |
| **Tipo**             | Roadmap estratégico de evolução (releases SemVer) |
| **Baseline**         | **v1.1.0** — Fase 2 Persistência ✅               |
| **Arquitetura base** | v1.0 (congelada)                                  |
| **Owner**            | Enterprise Architecture / Chief Architect         |
| **Última revisão**   | 2026-07-23                                        |
| **Audiência**        | Leadership, product, engenharia, investidores     |

**Referências:** [Roadmap 2.0](ROADMAP_2_0.md) · [Product Vision](PRODUCT_VISION.md) · [Capability Map](CAPABILITY_MAP.md) · [ATAM Scenarios](ATAM_ARCHITECTURE_SCENARIOS.md) · [AI Platform Architecture](AI_PLATFORM_ARCHITECTURE.md)

---

## 1. Linha temporal executiva

```mermaid
gantt
    title PE AI Studio — Evolução de Releases
    dateFormat YYYY-MM
    section v1.x Piloto
    v1.2 Messaging           :2026-08, 2M
    v1.3 Authentication      :2026-10, 2M
    v1.4 AI Orchestration    :2026-12, 3M
    v1.5 Observability       :2027-03, 2M
    section v2.x Produção
    v2.0 Production          :2027-05, 4M
    v2.5 Multi-tenant Scale  :2027-11, 5M
    section v3.x Plataforma
    v3.0 Enterprise Platform :2028-06, 6M
```

| Release  | Nome código    | Horizonte | Foco estratégico                 |
| -------- | -------------- | --------- | -------------------------------- |
| **v1.2** | **Pulse**      | +2 meses  | Event-driven desacoplamento      |
| **v1.3** | **Identity**   | +4 meses  | Multi-user piloto seguro         |
| **v1.4** | **Cognition**  | +7 meses  | IA + Knowledge Model piloto      |
| **v1.5** | **Insight**    | +10 meses | Observabilidade operacional      |
| **v2.0** | **Production** | +14 meses | Production-ready platform        |
| **v2.5** | **Scale**      | +20 meses | Multi-tenant + engines completos |
| **v3.0** | **Enterprise** | +28 meses | SaaS global + marketplace        |

_Estimativas: calendário indicativo; 1 sprint = 2 semanas, equipa core 4–6 engenheiros._

---

## 2. Matriz de evolução (resumo)

| Dimensão            | v1.2    | v1.3    | v1.4    | v1.5         | v2.0        | v2.5      | v3.0         |
| ------------------- | ------- | ------- | ------- | ------------ | ----------- | --------- | ------------ |
| **BCs activos**     | 2       | 2       | 4       | 4            | 5           | 8+        | 14           |
| **Engines activas** | 1       | 1       | 3       | 3            | 4           | 7         | 11           |
| **API use cases**   | 8       | 8       | 6 REST  | 6            | 8 REST      | 15+       | 25+          |
| **Auth**            | —       | JWT     | JWT     | JWT          | JWT+RBAC    | SSO       | SSO+SCIM     |
| **Messaging**       | In-proc | In-proc | In-proc | In-proc      | Broker      | Broker HA | Multi-region |
| **AI**              | —       | —       | Gateway | Gateway+OTel | Full ingest | RAG+Graph | Multi-model  |
| **Deploy**          | Dev     | Dev     | Staging | Staging      | Prod        | Prod HA   | Multi-region |

---

# v1.2 — Pulse (Messaging)

## Objetivos

1. Activar comunicação **event-driven** entre bounded contexts (ADR-0013).
2. Publicar domain events após persistência bem-sucedida.
3. Preparar handlers ACL sem acoplamento de entidades.
4. Manter domain/application **free** de SDKs de mensageria.

## Épicos

| ID  | Épico                  | Entregável                                      |
| --- | ---------------------- | ----------------------------------------------- |
| E1  | Event publication port | `DomainEventPublisher` + wiring DI              |
| E2  | In-process event bus   | Adapter infra + subscriber registry             |
| E3  | Outbox (condicional)   | ADR-0030 + tabela outbox se atomicidade exigida |
| E4  | ACL handlers stub      | KM + Studio Brain subscriber stubs              |
| E5  | Import-linter expand   | Contratos cross-BC                              |
| E6  | Sprint 3 close         | `SPRINT_3_VALIDATION.md`, docs tier-1           |

## Capacidades (Capability Map)

| ID   | Capability              | Estado alvo                   |
| ---- | ----------------------- | ----------------------------- |
| S4   | Integração e Mensageria | ✅ In-process bus             |
| C1.* | Inteligência Projecto   | 🟡 eventos dispatch           |
| S3   | Workflow                | 🟡 consome `WorkflowAdvanced` |

## Bounded Contexts

| BC                  | Evolução v1.2                         |
| ------------------- | ------------------------------------- |
| **Project Brain**   | ✅ publish all 9 events               |
| **Knowledge Model** | 🟡 stub handler `DocumentRegistered`  |
| **Studio Brain**    | 🟡 stub handler `ProjectBrainCreated` |
| Outros              | Scaffold unchanged                    |

## Engines

| Engine                | v1.2              |
| --------------------- | ----------------- |
| ATLAS (Project Brain) | ✅ event emission |
| AI Gateway            | —                 |
| Outros                | —                 |

## Arquitetura

| Camada         | Mudança                                         |
| -------------- | ----------------------------------------------- |
| Domain         | Minimal — events exist                          |
| Application    | Dispatch pós-save; `EventCollector` → publisher |
| Infrastructure | **Major** — bus, outbox optional, handlers      |
| Presentation   | Minor — DI wiring                               |

**ADRs:** ADR-0029 (publication pattern), ADR-0030 (outbox conditional)

## Migrações

| Tipo   | Acção                                         |
| ------ | --------------------------------------------- |
| DB     | Outbox table migration (se ADR-0030 Accepted) |
| Config | `PE_EVENT_BUS_ADAPTER=in_process`             |
| Dados  | Nenhuma migração de negócio                   |

## Breaking Changes

| Change                 | Impacto                  | Mitigação            |
| ---------------------- | ------------------------ | -------------------- |
| Nenhum API breaking    | —                        | SemVer minor         |
| Event envelope interno | Subscribers must use ACL | Documentar schema v1 |

## Riscos

| Risco                   | Prob. | Mitigação                   |
| ----------------------- | ----- | --------------------------- |
| Dual-write DB+bus       | Média | Outbox ADR-0030             |
| Handler não-idempotente | Média | ProcessedEventStore pattern |
| Scope creep broker      | Alta  | In-process only             |

## Estimativas

| Métrica      | Valor            |
| ------------ | ---------------- |
| Sprints      | **2** (Sprint 3) |
| Person-weeks | 8–12             |
| ADRs         | 2                |
| Testes novos | +25–35           |

## KPIs

| KPI                    | Meta v1.2                      |
| ---------------------- | ------------------------------ |
| KPI-E01                | ≥ 175 tests, 0 fail            |
| KPI-E04                | ADR-0029 Accepted antes código |
| Event dispatch rate    | 100% write UCs emit events     |
| Handler contract tests | ≥ 2 cross-BC                   |

## Definition of Done

- [ ] Todos eventos Phase 1 publicados pós-use-case success
- [ ] ≥1 subscriber recebe `ProjectBrainCreated` em integration test
- [ ] Zero imports FastAPI/broker em domain/application
- [ ] Idempotency pattern documentado + 1 handler exemplo
- [ ] `make ci` + `make docs-check` green
- [ ] `SPRINT_3_VALIDATION.md` approved
- [ ] Tag **`v1.2.0`**

---

# v1.3 — Identity (Authentication)

## Objetivos

1. Verificar identidade do caller em **todos** endpoints REST.
2. Separar **authentication** (quem chama) de **authorship** (quem decide) — ADR-0015.
3. Inject `ActorId` verificado nos commands na presentation boundary.
4. Preparar multi-user piloto em escritório.

## Épicos

| ID  | Épico                  | Entregável                            |
| --- | ---------------------- | ------------------------------------- |
| E1  | Auth middleware        | JWT/API key FastAPI                   |
| E2  | OpenAPI security       | Bearer scheme documented              |
| E3  | Actor injection        | Presentation → command mapping        |
| E4  | Human Actors scaffold  | `HumanActor` entity + repo stub       |
| E5  | Auth integration tests | 401/403/200 matrix                    |
| E6  | Tenant scoping prep    | `studio_id` claim in token (optional) |
| E7  | Sprint 4 close         | Validation docs                       |

## Capacidades

| ID   | Capability                     | Estado                         |
| ---- | ------------------------------ | ------------------------------ |
| S1   | Identidade, Acesso e Segurança | ✅ JWT                         |
| S2   | Autoria e Conformidade         | ✅ unchanged + auth separation |
| C1.3 | Decisões (authored)            | 🟡 verified ActorId            |

## Bounded Contexts

| BC                   | Evolução                        |
| -------------------- | ------------------------------- |
| **Project Brain**    | Receives verified ActorId       |
| **Human Actors**     | 🟡 entity + repository scaffold |
| **Presentation/API** | **Major** auth middleware       |

## Engines

| Engine                     | v1.3               |
| -------------------------- | ------------------ |
| Human Collaboration Engine | 🟡 scaffold        |
| ATLAS                      | Auth-protected API |

## Arquitetura

**ADRs:** ADR-0031 (token strategy), ADR-0032 (authz placement)

## Migrações

| Tipo   | Acção                                                |
| ------ | ---------------------------------------------------- |
| DB     | Optional `human_actors` table                        |
| API    | **All endpoints require auth** — clients must update |
| Config | `JWT_SECRET`, `AUTH_PROVIDER`                        |

## Breaking Changes

| Change                          | SemVer     | Mitigação                                                                |
| ------------------------------- | ---------- | ------------------------------------------------------------------------ |
| **API requires authentication** | Minor*     | Migration guide; dev tokens in README                                    |
| Anonymous access removed        | Behavioral | Breaking for unauthenticated clients → document as **minor with notice** |

_\*Consider v1.3.0 release notes "action required" even under minor SemVer policy for API consumers._

## Riscos

| Risco                         | Mitigação                  |
| ----------------------------- | -------------------------- |
| JWT conflated with authorship | ADR-0015 review checklist  |
| Auth in domain layer          | Import-linter + arch tests |
| IAM scope creep               | PB endpoints only          |

## Estimativas

| Métrica      | Valor |
| ------------ | ----- |
| Sprints      | **2** |
| Person-weeks | 8–10  |
| ADRs         | 2     |

## KPIs

| KPI                     | Meta                |
| ----------------------- | ------------------- |
| Unauthorized block rate | 100%                |
| Auth test coverage      | 100% endpoints      |
| KPI-P01                 | 1 piloto multi-user |

## Definition of Done

- [ ] All REST endpoints require auth
- [ ] AuthorshipGuard rejects AI authors (unchanged)
- [ ] Domain zero auth-provider imports
- [ ] OpenAPI documents security scheme
- [ ] Tag **`v1.3.0`**

---

# v1.4 — Cognition (AI Orchestration)

## Objetivos

1. Implementar **AI Gateway** operacional (ADR-0014).
2. Entregar **Knowledge Model** BC piloto + ingestão documental E2E.
3. **Intent Engine** declare + decompose (human confirm).
4. Expandir REST para 6/8 use cases + ingestion trigger.
5. RAG básico + embeddings para extracção.

## Épicos

| ID  | Épico                       | Entregável                                     |
| --- | --------------------------- | ---------------------------------------------- |
| E1  | AI Gateway core             | OpenAI provider, Prompt Manager, Model Router  |
| E2  | Context Builder v1          | PB snapshot ACL + RAG basic                    |
| E3  | Knowledge Model domain      | `KnowledgeScope`, items, events                |
| E4  | Document ingestion pipeline | Register → extract → `KnowledgeItemAdded`      |
| E5  | Intent Engine domain        | `IntentCollection`, decomposer port            |
| E6  | KM ↔ PB handlers            | ACL `DocumentRegistered`, `KnowledgeItemAdded` |
| E7  | Human review gate           | `REQUIRES_REVIEW` flow                         |
| E8  | Cost Optimizer v1           | Studio daily cap                               |
| E9  | Sprint 5 close              | E2E ingestion test                             |

## Capacidades

| ID   | Capability          | Estado              |
| ---- | ------------------- | ------------------- |
| C2.* | Gestão Conhecimento | ✅ piloto           |
| C3.1 | Declaração Intenção | ✅ piloto           |
| C1.2 | Registo Documental  | ✅ ingestão IA      |
| S4   | Mensageria          | ✅ KM handlers live |

## Bounded Contexts

| BC                  | Estado v1.4               |
| ------------------- | ------------------------- |
| **Project Brain**   | 🟡 `KnowledgeScopeRef` VO |
| **Knowledge Model** | ✅ domain + infra         |
| **Intent Engine**   | ✅ domain + infra         |
| **AI Gateway**      | ✅ operational            |
| Design Language     | Scaffold                  |

## Engines

| Engine        | v1.4             |
| ------------- | ---------------- |
| ATLAS         | PB + KM + Intent |
| AI Gateway    | ✅ full v1       |
| Design Critic | —                |
| Workflow      | 🟡 inline gates  |

## Arquitetura

| Componente               | Novo                                       |
| ------------------------ | ------------------------------------------ |
| `ai_gateway/`            | Gateway, prompts, embeddings, RAG, routing |
| `atlas/knowledge_model/` | Full 4-layer                               |
| `atlas/intent_engine/`   | Full 4-layer                               |
| Vector store             | PgVector adapter (infra)                   |

**ADRs:** ADR-0033 (LLM provider), ADR-0034 (ingestion boundaries), ADR-0030 AI Platform Architecture

## Migrações

| Tipo   | Acção                                                           |
| ------ | --------------------------------------------------------------- |
| DB     | KM tables, vector extension, intent tables                      |
| PB     | Add `knowledge_scope_ref`, `intent_collection_ref` columns      |
| Events | New: `KnowledgeItemAdded`, `IntentDeclared`, `DocumentIngested` |
| Config | `OPENAI_API_KEY`, AI budgets                                    |

## Breaking Changes

| Change                            | Impact                                 |
| --------------------------------- | -------------------------------------- |
| New required env vars for AI      | Ops                                    |
| Document ingestion async behavior | API returns before extraction complete |
| Event schema additions            | Backward compatible (new events)       |

## Riscos

| Risco                    | Mitigação                            |
| ------------------------ | ------------------------------------ |
| AI cost overrun          | Cost Optimizer caps                  |
| Hallucinated constraints | Confidence + human review            |
| ai_gateway domain leak   | Import-linter                        |
| KM/PB sync bugs          | Idempotent handlers + contract tests |

## Estimativas

| Métrica      | Valor                       |
| ------------ | --------------------------- |
| Sprints      | **3**                       |
| Person-weeks | 18–24                       |
| ADRs         | 3                           |
| Testes       | +60–80 (target ≥ 240 total) |

## KPIs

| KPI                                | Meta v1.4                       |
| ---------------------------------- | ------------------------------- |
| KPI-P03                            | ≥ 3 docs ingested/project pilot |
| Extraction schema valid rate       | ≥ 99%                           |
| Human review rate (low confidence) | tracked                         |
| AI cost/project pilot              | < $25/day                       |
| KPI-E01                            | ≥ 240 tests                     |

## Definition of Done

- [ ] All AI calls via `ai_gateway`
- [ ] Zero AI SDK in domain/application
- [ ] E2E: register doc → extract → `KnowledgeItemAdded` → PB ref update
- [ ] Intent declare + decompose with human confirm path
- [ ] Authorship invariants under AI flows
- [ ] Tag **`v1.4.0`**

---

# v1.5 — Insight (Observability)

## Objetivos

1. Instrumentar plataforma com **OpenTelemetry** (ADR-0035).
2. Correlation IDs end-to-end (API → UC → DB → AI → events).
3. Dashboards AI cost, latency, quality proxies.
4. Readiness para staging sob carga piloto.
5. **Design Critic** BC scaffold + piloto interno.

## Épicos

| ID  | Épico                  | Entregável                 |
| --- | ---------------------- | -------------------------- |
| E1  | OTel middleware        | FastAPI + spans            |
| E2  | AI Gateway telemetry   | Token/cost/latency metrics |
| E3  | Event bus metrics      | Lag, DLQ depth             |
| E4  | Health checks          | Liveness/readiness         |
| E5  | Structured logging     | JSON logs + correlation_id |
| E6  | Design Critic scaffold | Domain + 1 eval dimension  |
| E7  | Fallback Router v1     | Anthropic/OpenRouter       |
| E8  | Prompt Optimizer CI    | Golden eval pipeline       |
| E9  | Sprint 6 close         | Observability runbook      |

## Capacidades

| ID   | Capability      | Estado      |
| ---- | --------------- | ----------- |
| S6   | Observabilidade | ✅ baseline |
| C4.1 | Crítica Formal  | 🟡 scaffold |
| S4   | Mensageria      | 🟡 metrics  |

## Bounded Contexts

| BC                | v1.5               |
| ----------------- | ------------------ |
| **Design Critic** | 🟡 domain scaffold |
| All existing      | + instrumentation  |

## Engines

| Engine        | v1.5                   |
| ------------- | ---------------------- |
| Design Critic | 🟡 scaffold            |
| AI Gateway    | + telemetry + fallback |

## Arquitetura

**ADRs:** ADR-0035 (OTel stack), ADR-0036 (correlation propagation)

## Migrações

| Tipo   | Acção                      |
| ------ | -------------------------- |
| Config | OTel exporter endpoints    |
| Deploy | Sidecar/collector optional |
| DB     | None                       |

## Breaking Changes

| Change                     | Impact                      |
| -------------------------- | --------------------------- |
| Log format JSON structured | Log parsers may need update |
| None API breaking          | —                           |

## Riscos

| Risco                | Mitigação         |
| -------------------- | ----------------- |
| OTel in domain       | Port-only pattern |
| Metric cardinality   | Label discipline  |
| Performance overhead | Sampling 10% prod |

## Estimativas

| Métrica      | Valor |
| ------------ | ----- |
| Sprints      | **2** |
| Person-weeks | 10–14 |

## KPIs

| KPI                 | Meta v1.5                     |
| ------------------- | ----------------------------- |
| KPI-O04             | API read p95 < 250ms measured |
| Trace coverage      | ≥ 95% requests                |
| MTTD                | < 5 min (simulated drill)     |
| AI fallback success | ≥ 90% in drill                |

## Definition of Done

- [ ] Trace ID in all request logs
- [ ] Key use cases + AI calls emit spans
- [ ] Zero OTel SDK in domain
- [ ] Dashboards: latency, errors, AI cost
- [ ] Tag **`v1.5.0`**

---

# v2.0 — Production

## Objetivos

1. **Production-ready** — staging + prod deploy, SLA 99.5%.
2. **Message broker** + background workers (Redis/RabbitMQ).
3. **8/8** Project Brain REST use cases.
4. **Bootstrap** platform (`src/bootstrap/`, config YAML) — ADR-0019–0023.
5. Segundo BC piloto completo (Knowledge Model ou Intent production).
6. Async jobs (`202 Accepted` + status API).
7. Extract `WorkflowGatekeeper` → platform/workflow (dívida D-01).

## Épicos

| ID  | Épico                    | Entregável                    |
| --- | ------------------------ | ----------------------------- |
| E1  | Message broker           | ADR-0037 + adapter            |
| E2  | Background workers       | Ingestion, event consumers    |
| E3  | Bootstrap & config       | ADR-0022 production config    |
| E4  | Full REST surface        | 8 PB use cases                |
| E5  | Workflow BC extract      | `WorkflowGatekeeper` service  |
| E6  | Architecture tests       | ADR-0023 blocking CI          |
| E7  | Production deploy guide  | Runbooks PostgreSQL, rollback |
| E8  | Studio Brain scaffold    | Firm aggregate pilot          |
| E9  | ORION/NEXUS adapter stub | Rhino POC optional            |
| E10 | Quality gates Phase 3–4  | Coverage thresholds blocking  |
| E11 | Platform validation      | Staging sign-off              |

## Capacidades

| ID   | Capability            | Estado v2.0       |
| ---- | --------------------- | ----------------- |
| C1.* | Inteligência Projecto | ✅ full           |
| C2.* | Conhecimento          | ✅ production     |
| C3.* | Intenção              | ✅ production     |
| S3   | Workflow              | ✅ extracted      |
| S5   | Persistência          | ✅ PG prod        |
| S6   | Observabilidade       | ✅ blocking gates |

## Bounded Contexts

| BC              | v2.0                      |
| --------------- | ------------------------- |
| Project Brain   | ✅ complete facets (refs) |
| Knowledge Model | ✅ production             |
| Intent Engine   | ✅ production             |
| Workflow        | ✅ extracted              |
| Studio Brain    | 🟡 scaffold               |
| Human Actors    | 🟡 linked to auth         |
| Design Critic   | 🟡 pilot 1 dimension      |
| ORION/NEXUS     | Scaffold + POC            |

## Engines

| Engine              | v2.0                      |
| ------------------- | ------------------------- |
| ATLAS               | Full cognitive path pilot |
| AI Gateway          | Production                |
| Design Critic       | Pilot                     |
| ORION               | POC                       |
| NEXUS               | POC (Rhino)               |
| Workflow Engine     | ✅                        |
| Human Collaboration | 🟡                        |

## Arquitetura

| Mudança          | Detalhe                  |
| ---------------- | ------------------------ |
| `src/bootstrap/` | Composition root unified |
| Broker           | Redis/RabbitMQ           |
| Workers          | Celery/ARQ/custom        |
| HA PostgreSQL    | Primary + replica        |
| Docs gate        | CI blocking tier-1       |

**ADRs:** 0037 broker, 0038 deploy topology, 0039 job orchestration

## Migrações

| Tipo     | Acção                                             |
| -------- | ------------------------------------------------- |
| DB       | Workflow tables; outbox production; studio tables |
| Config   | YAML replaces env-var interim                     |
| Package  | `platform/` rename if ADR-0019                    |
| Events   | `ProjectCompleted`, `ProjectArchived`             |
| Geometry | Begin NEXUS ownership migration                   |

## Breaking Changes

| Change                         | SemVer     | Mitigação       |
| ------------------------------ | ---------- | --------------- |
| Config format YAML vs env-only | **Major**  | Migration guide |
| Workflow service extraction    | Internal   | PB API stable   |
| Async ingestion default        | Behavioral | API docs        |
| Min PostgreSQL 15 + pgvector   | Ops        | Runbook         |

## Riscos

| Risco                            | Mitigação              |
| -------------------------------- | ---------------------- |
| Structural ADR breaks CI         | Dedicated sprint slice |
| Production without observability | v1.5 prerequisite      |
| Multi-BC scope creep             | 1 pilot BC rule        |
| Broker ops complexity            | Managed Redis option   |

## Estimativas

| Métrica      | Valor                           |
| ------------ | ------------------------------- |
| Sprints      | **4**                           |
| Person-weeks | 32–40                           |
| Team         | 5–6 engineers + 1 SRE part-time |

## KPIs

| KPI     | Meta v2.0                     |
| ------- | ----------------------------- |
| KPI-O01 | Availability ≥ 99.5%          |
| KPI-P01 | ≥ 3 pilot projects production |
| KPI-P02 | ≥ 10 decisions/project avg    |
| KPI-E01 | ≥ 300 tests                   |
| KPI-O03 | Rollback drill < 30 min       |
| CS-05   | Staging validated             |

## Definition of Done

- [ ] Staging deployment successful
- [ ] Background jobs operational
- [ ] All quality gates blocking CI
- [ ] Bootstrap replaces env interim
- [ ] 8/8 REST use cases documented + tested
- [ ] Production runbook approved
- [ ] Tag **`v2.0.0`**

---

# v2.5 — Scale (Multi-tenant & Engines)

## Objetivos

1. **Multi-tenant SaaS** — isolamento `studio_id`, billing, quotas.
2. **Engines completos** — Design Critic, ORION, NEXUS, LUMEN em produção limitada.
3. **Studio Brain** + **Knowledge Repository** piloto firma.
4. **Knowledge Graph** hybrid retrieval production.
5. **Genome** piloto (2 domínios: spatial + material).
6. HA deployment multi-AZ.

## Épicos

| ID  | Épico                     | Entregável                            |
| --- | ------------------------- | ------------------------------------- |
| E1  | Multi-tenancy             | Row-level security + vector partition |
| E2  | SSO integration           | OIDC/SAML (Okta, Azure AD)            |
| E3  | Studio Brain              | Firm aggregate production             |
| E4  | Knowledge Repository      | Lessons, failures, best practices     |
| E5  | Design Critic production  | Multi-dimension eval                  |
| E6  | ORION + Grasshopper       | Parametric execution production       |
| E7  | NEXUS Rhino adapter       | Geometry refs ownership reconciled    |
| E8  | LUMEN render pipeline     | Presentation packages                 |
| E9  | Genome spatial + material | Learning pipeline                     |
| E10 | Design Language BC        | Apply + interpret                     |
| E11 | HA infrastructure         | Multi-AZ, autoscaling                 |
| E12 | Billing & quotas          | Per-studio AI budget enforcement      |

## Capacidades

| Capability | v2.5                       |
| ---------- | -------------------------- |
| C4.*       | Avaliação Design ✅        |
| C5.*       | Execução Espacial ✅       |
| C6.*       | Inteligência Escritório 🟡 |
| C3.2       | Linguagem Design ✅        |
| S1         | Auth ✅ SSO                |

## Bounded Contexts (activos)

Project Brain · Knowledge Model · Intent Engine · Design Language · Design Critic · Workflow · Studio Brain · Knowledge Repository · Human Actors · ORION · NEXUS · LUMEN · Genome (×2 domains)

## Engines

| Engine              | v2.5           |
| ------------------- | -------------- |
| ATLAS               | ✅ full        |
| Design Critic       | ✅             |
| ORION               | ✅             |
| NEXUS               | ✅             |
| LUMEN               | ✅             |
| Genome              | 🟡 ×2          |
| AI Gateway          | Multi-provider |
| Workflow            | ✅             |
| Human Collaboration | ✅             |

## Arquitetura

| Evolução  | Detalhe                            |
| --------- | ---------------------------------- |
| Tenancy   | `studio_id` en todas queries/repos |
| Vector    | Per-studio indexes                 |
| Execution | Worker pools isolados GH/Rhino     |
| Event bus | HA cluster                         |
| API       | Rate limiting per tenant           |

**ADRs:** 0040 multi-tenancy, 0041 SSO, 0042 geometry ownership, 0043 genome learning

## Migrações

| Tipo   | Acção                                           |
| ------ | ----------------------------------------------- |
| DB     | `studio_id` column all tables; RLS policies     |
| Events | `GeometryReferenceRegistered` publisher → NEXUS |
| Auth   | Migrate to OIDC                                 |
| Data   | Studio assignment for existing pilots           |

## Breaking Changes

| Change                               | SemVer                 |
| ------------------------------------ | ---------------------- |
| **`studio_id` required** in API      | Major                  |
| Geometry event publisher change      | Major (consumers)      |
| SSO replaces dev JWT-only            | Major for auth clients |
| API pagination mandatory large lists | Minor                  |

## Riscos

| Risco             | Mitigação                      |
| ----------------- | ------------------------------ |
| Cross-tenant leak | Pen test + RLS + ATAM PRIV-002 |
| Rhino worker ops  | Dedicated infra team           |
| Scope explosion   | Engine rollout phased          |
| SSO complexity    | Identity provider abstraction  |

## Estimativas

| Métrica      | Valor          |
| ------------ | -------------- |
| Sprints      | **5**          |
| Person-weeks | 50–65          |
| Team         | 8–10 engineers |

## KPIs

| KPI                    | Meta v2.5                           |
| ---------------------- | ----------------------------------- |
| KPI-P01                | ≥ 10 studios                        |
| KPI-P05                | NPS ≥ 40                            |
| KPI-O01                | 99.7% availability                  |
| Engines adoption       | ≥ 50% projects use ORION/NEXUS path |
| Cross-tenant incidents | **0**                               |
| AI cost/studio         | Reported monthly                    |

## Definition of Done

- [ ] ≥ 2 studios production multi-tenant
- [ ] Design Critic + ORION + NEXUS E2E on real project
- [ ] Studio Brain indexes projects
- [ ] Genome 2 domains with human-approved principles
- [ ] Pen test passed
- [ ] HA failover drill passed
- [ ] Tag **`v2.5.0`**

---

# v3.0 — Enterprise (Global Platform)

## Objetivos

1. **Enterprise SaaS global** — multi-region, compliance (GDPR, SOC2 path).
2. **Todos BCs** operacionais — 14 BCs, 11 engines.
3. **Genome ×7** completo + aprendizagem cross-project.
4. **Marketplace** adapters/plugins terceiros.
5. **Reasoning & Planning** engine production.
6. **Event sourcing** audit trail immutável.
7. **Self-serve** onboarding studio.

## Épicos

| ID  | Épico                 | Entregável                              |
| --- | --------------------- | --------------------------------------- |
| E1  | Multi-region deploy   | EU + US stacks                          |
| E2  | Compliance package    | GDPR DSR, SOC2 controls                 |
| E3  | Genome ×7 complete    | All domains production                  |
| E4  | Reasoning & Planning  | ATLAS planning engine                   |
| E5  | Marketplace SDK       | Plugin API + subscriber registry        |
| E6  | Event store audit     | Immutable audit log                     |
| E7  | Self-serve onboarding | Studio provisioning API                 |
| E8  | Advanced AI           | Multi-model routing, fine-tune optional |
| E9  | Enterprise admin      | SCIM, audit export, RBAC roles          |
| E10 | LUMEN + Kling video   | Storyboard pipeline                     |
| E11 | Partner integrations  | Revit, BIM 360 connectors               |
| E12 | SLA tiering           | Gold/Silver studio tiers                |

## Capacidades

**Todas C1–C6 + S1–S6** — estado ✅ production ou ✅ enterprise-grade.

## Bounded Contexts

**All 14 BCs** per Domain Model — fully implemented.

## Engines

| Engine              | v3.0                                      |
| ------------------- | ----------------------------------------- |
| All 11 engines      | ✅ production                             |
| AI Gateway          | Enterprise (multi-region, data residency) |
| Marketplace runtime | ✅                                        |

## Arquitetura

| Pilar         | v3.0                                     |
| ------------- | ---------------------------------------- |
| Deployment    | Multi-region K8s, data residency routing |
| Data          | Event store + CQRS read models           |
| Security      | SOC2 controls, encryption at rest        |
| Extensibility | Plugin SDK, webhook subscriptions        |
| AI            | Model Router per region; EU-only routes  |

**ADRs:** 0044 multi-region, 0045 marketplace, 0046 event store, 0047 compliance

## Migrações

| Tipo     | Acção                                    |
| -------- | ---------------------------------------- |
| Platform | v2.5 → v3.0 migration wizard             |
| Audit    | Backfill event store from outbox history |
| Genome   | Migrate 2 → 7 domains                    |
| Billing  | New subscription model                   |

## Breaking Changes

| Change                                 | SemVer                       |
| -------------------------------------- | ---------------------------- |
| Marketplace plugin API v1              | New (additive)               |
| Event store as audit source of truth   | Major for audit integrations |
| Some REST v1 deprecated → v2 API       | Major                        |
| SCIM replaces manual user provisioning | Major for admin              |

## Riscos

| Risco                    | Mitigação                      |
| ------------------------ | ------------------------------ |
| Multi-region consistency | CRDT/eventual + conflict rules |
| SOC2 audit failure       | Compliance sprint dedicated    |
| Marketplace security     | Plugin sandbox + review        |
| Organizational scale     | Platform team split            |

## Estimativas

| Métrica      | Valor                                 |
| ------------ | ------------------------------------- |
| Sprints      | **6**                                 |
| Person-weeks | 70–90                                 |
| Team         | 12–15 engineers + platform + security |

## KPIs

| KPI                      | Meta v3.0             |
| ------------------------ | --------------------- |
| Active studios           | ≥ 50                  |
| ARR target               | Business-defined      |
| KPI-O01                  | 99.9% availability    |
| Compliance               | SOC2 Type I ready     |
| Marketplace plugins      | ≥ 5 certified         |
| Genome principles/studio | ≥ 20 approved         |
| API v2 adoption          | 100% new integrations |

## Definition of Done

- [ ] Multi-region prod (EU + US)
- [ ] All BCs have ≥1 production use case
- [ ] SOC2 control matrix documented + audit scheduled
- [ ] Marketplace SDK published + 2 partner plugins
- [ ] Event store audit reconstructs any decision trail
- [ ] Self-serve studio onboarding E2E
- [ ] Tag **`v3.0.0`**

---

## 3. Mapa de épicos transversal

```mermaid
flowchart LR
    subgraph v12 [v1.2]
        E12[Event Bus]
    end
    subgraph v13 [v1.3]
        E13[Auth]
    end
    subgraph v14 [v1.4]
        E14[AI + KM + Intent]
    end
    subgraph v15 [v1.5]
        E15[Observability]
    end
    subgraph v20 [v2.0]
        E20[Production]
    end
    subgraph v25 [v2.5]
        E25[Scale + Engines]
    end
    subgraph v30 [v3.0]
        E30[Enterprise]
    end

    v12 --> v13 --> v14 --> v15 --> v20 --> v25 --> v30
```

---

## 4. ADR roadmap consolidado

| ADR         | Release | Tópico                   |
| ----------- | ------- | ------------------------ |
| ADR-0029    | v1.2    | Event publication        |
| ADR-0030    | v1.2    | Outbox (conditional)     |
| ADR-0031    | v1.3    | Authentication           |
| ADR-0032    | v1.3    | Authorization            |
| ADR-0033    | v1.4    | LLM provider             |
| ADR-0034    | v1.4    | Ingestion boundaries     |
| ADR-0030-AI | v1.4    | AI Platform Architecture |
| ADR-0035    | v1.5    | Observability            |
| ADR-0036    | v1.5    | Correlation              |
| ADR-0037    | v2.0    | Message broker           |
| ADR-0038    | v2.0    | Deploy topology          |
| ADR-0039    | v2.0    | Background jobs          |
| ADR-0040    | v2.5    | Multi-tenancy            |
| ADR-0041    | v2.5    | SSO                      |
| ADR-0042    | v2.5    | Geometry ownership       |
| ADR-0043    | v2.5    | Genome learning          |
| ADR-0044    | v3.0    | Multi-region             |
| ADR-0045    | v3.0    | Marketplace              |
| ADR-0046    | v3.0    | Event store audit        |
| ADR-0047    | v3.0    | Compliance               |

---

## 5. KPIs consolidados por release

| KPI                     | v1.2 | v1.3 | v1.4 | v1.5 | v2.0   | v2.5    | v3.0   |
| ----------------------- | ---- | ---- | ---- | ---- | ------ | ------- | ------ |
| Tests (E01)             | 175  | 185  | 240  | 260  | 300    | 400     | 500+   |
| Pilot projects (P01)    | 1    | 1    | 2    | 2    | 3      | 10      | 50     |
| API p95 ms (O04)        | —    | —    | —    | 250  | 200    | 200     | 150    |
| Availability (O01)      | —    | —    | —    | —    | 99.5%  | 99.7%   | 99.9%  |
| Decisions/project (P02) | 5    | 5    | 8    | 8    | 10     | 15      | 20     |
| AI cost control         | —    | —    | cap  | cap  | budget | billing | tiered |

---

## 6. Riscos transversais (programa)

| ID    | Risco                 | Releases afectados | Owner            |
| ----- | --------------------- | ------------------ | ---------------- |
| RP-01 | Percepção "plugin GH" | v1.4–v2.5          | Product          |
| RT-01 | Dual-write            | v1.2               | Architecture     |
| RT-04 | AI cost               | v1.4+              | AI Platform      |
| RT-05 | Structural debt       | v2.0               | Architecture     |
| RO-04 | Key person dependency | all                | Engineering mgmt |
| RC-01 | Cross-tenant leak     | v2.5+              | Security         |
| RC-02 | Compliance delay      | v3.0               | Legal/Security   |

---

## 7. Princípios de evolução (invioláveis)

1. **Constitution** — knowledge before geometry; human authorship; traceability.
2. **Architecture v1.0 frozen** — mudanças via ADR + CTO.
3. **Extend, do not invade** — domain inner layers estáveis.
4. **SemVer** — breaking changes apenas em major ou documentados.
5. **No skip releases** — v1.2 antes de v1.3, etc.
6. **ADR before code** — 100% features arquitecturais.

---

## 8. Referências

| Documento                                              | Papel                    |
| ------------------------------------------------------ | ------------------------ |
| [CAPABILITY_MAP.md](CAPABILITY_MAP.md)                 | Capabilities por release |
| [ENGINES_CATALOG.md](ENGINES_CATALOG.md)               | Engines maturity         |
| [DOMAIN_MODEL.md](DOMAIN_MODEL.md)                     | BC phases D1–D5          |
| [RELEASE_EXECUTION_PLAN.md](RELEASE_EXECUTION_PLAN.md) | Git release v1.1         |

---

## Histórico do Documento

| Versão | Data       | Alterações                                           |
| ------ | ---------- | ---------------------------------------------------- |
| 1.0    | 2026-07-23 | Plano evolução v1.2 → v3.0 — Enterprise Architecture |
