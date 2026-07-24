# Product Vision — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                                                    |
| ----------------------------- | ------------------------------------------------------------------------ |
| **Versão**                    | 1.0                                                                      |
| **Status**                    | Ativo                                                                    |
| **Tipo**                      | Product Vision — documento estratégico de produto                        |
| **Arquitetura de referência** | v1.0 (congelada)                                                         |
| **Release atual**             | v1.1.0 — Fase 2 Persistência                                             |
| **Próximo marco**             | v1.2.0 — Fase 3 Messaging                                                |
| **Owner**                     | Software Architecture / Product                                          |
| **Última revisão**            | 2026-07-23                                                               |
| **Audiência**                 | C-level, product owners, arquitetos, engenharia, investidores, parceiros |

**Referências:** [Constitution](00_Constitution.md) · [Engineering Golden Rules](ENGINEERING_GOLDEN_RULES.md) · [Software Architecture Bible](Software_Architecture_Bible.md) · [Roadmap 2.0](ROADMAP_2_0.md)

---

## 1. Propósito

PE AI Studio existe para **transformar a prática arquitetônica** de um fluxo centrado em geometria para um fluxo centrado em **conhecimento verificável**. A plataforma garante que briefings, manuais, brandbooks, decisões e restrições sejam compreendidos, registrados e rastreados **antes** de qualquer execução geométrica ou assistida por IA.

O propósito não é gerar modelos mais rápido — é **governar a inteligência do projeto** de forma auditável, preservando a autoria humana e subordinando ferramentas de execução (Rhino, Grasshopper e similares) ao cérebro do projeto.

---

## 2. Missão

**Construir a plataforma de inteligência arquitetônica que coloca conhecimento antes da geometria**, permitindo que escritórios de arquitetura e equipes multidisciplinares registrem, reasonem e evoluam projetos com rastreabilidade total — com IA como assistente, nunca como substituto do arquiteto.

### Princípios invioláveis (Constitution)

1. Conhecimento antes da geometria.
2. Autoria humana preservada.
3. Toda decisão rastreável.
4. Rhino e Grasshopper são motores de execução.
5. IA assiste; nunca substitui o arquitecto.

---

## 3. Público-alvo

### Primário

| Segmento                                   | Perfil                                                        | Necessidade central                                                      |
| ------------------------------------------ | ------------------------------------------------------------- | ------------------------------------------------------------------------ |
| **Escritórios de arquitetura**             | 5–50 profissionais; projetos complexos com briefings extensos | Centralizar verdade do projeto; reduzir retrabalho por perda de contexto |
| **Arquitetos sénior / diretores técnicos** | Responsáveis por decisões e conformidade                      | Rastreabilidade de decisões; auditoria de restrições e workflow          |
| **Equipas BIM / computacional**            | Grasshopper, Rhino, pipelines paramétricos                    | API estável entre conhecimento do projeto e execução geométrica          |

### Secundário

| Segmento                               | Perfil                     | Necessidade central                                    |
| -------------------------------------- | -------------------------- | ------------------------------------------------------ |
| **Desenvolvedores de ferramentas AEC** | Integradores, plugins      | Contratos REST/eventos; bounded contexts extensíveis   |
| **Consultores de processo**            | Qualidade, ISO, compliance | Evidência documental de decisões e gates de workflow   |
| **Parceiros de IA**                    | LLM, RAG, visão            | Gateway isolado (ADR-0014) sem contaminação do domínio |

### Fora de escopo (v1.x)

- Renderização ou modelagem 3D como produto core.
- Substituição de ferramentas CAD/BIM existentes.
- Mercado residencial DIY ou consumidor final.

---

## 4. Proposta de valor

| Para quem      | Valor entregue                                                                                                                                    |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Escritório** | Um **Project Brain** canónico por projeto — fonte única de verdade para identidade, cliente, documentos, decisões, restrições, tarefas e workflow |
| **Arquiteto**  | Decisões imutáveis e rastreáveis; autoria humana protegida mesmo com assistência de IA                                                            |
| **Engenharia** | Arquitetura Clean + DDD testável; adapters substituíveis; releases SemVer previsíveis                                                             |
| **Operações**  | Persistência durável (SQLite dev / PostgreSQL prod); caminho claro para produção (`v2.0.0`)                                                       |

### Elevator pitch

> _PE AI Studio é a plataforma que faz o projeto “pensar” antes de desenhar — registando conhecimento, decisões e restrições de forma durável e auditável, e só então orquestrando execução geométrica e assistência de IA._

---

## 5. Diferenciais competitivos

| Diferencial                      | Descrição                                               | Concorrentes típicos                          |
| -------------------------------- | ------------------------------------------------------- | --------------------------------------------- |
| **Knowledge-first**              | Geometria e IA são downstream do conhecimento registado | Ferramentas CAD/IA centradas em output visual |
| **Project Brain canónico**       | Agregado DDD com invariantes de domínio explícitos      | Ficheiros dispersos, Notion, emails           |
| **Autoria preservada**           | Separação autenticação vs autoria (ADR-0015)            | IA que “decide” sem accountability            |
| **Arquitetura enterprise**       | Clean Architecture, ADRs, gates de qualidade, C4        | MVPs monolíticos sem governança               |
| **Motores cognitivos modulares** | ATLAS, ORION, Design Critic, NEXUS — bounded contexts   | Plataforma monolítica única                   |
| **Execução desacoplada**         | Rhino/Grasshopper como adapters, não como verdade       | Lock-in geométrico                            |
| **Event-driven (roadmap)**       | Comunicação inter-engine via eventos (ADR-0013)         | Integrações point-to-point frágeis            |
| **AI Gateway isolado**           | IA nunca importada no domínio (ADR-0014)                | LLM embebido em regras de negócio             |

---

## 6. Funcionalidades macro

### 6.1 Estado actual (v1.1.0 — entregue)

| Domínio           | Capacidade                                                       | Status       |
| ----------------- | ---------------------------------------------------------------- | ------------ |
| **Project Brain** | Agregado completo — identidade, cliente, workflow, brand profile | Implementado |
| **Casos de uso**  | 8 use cases de aplicação (orquestração)                          | Implementado |
| **API REST**      | Create / Get Project Brain + health + OpenAPI                    | Implementado |
| **Persistência**  | InMemory, SQLite, PostgreSQL; snapshot agregado; Alembic         | Implementado |
| **Composição**    | Factory env-driven (`PE_REPOSITORY_ADAPTER`)                     | Implementado |
| **Qualidade**     | 173 testes; CI; import-linter; docs-check                        | Implementado |

### 6.2 Visão de produto (capacidades alvo)

| Área                        | Capacidades macro                                                              |
| --------------------------- | ------------------------------------------------------------------------------ |
| **Inteligência de projeto** | Project Brain, Studio Brain, workflow com gatekeeper, decisões imutáveis       |
| **Conhecimento**            | Ingestão de briefings/manuais/brandbooks; metadados; extração assistida por IA |
| **Raciocínio**              | Intent Engine, Design Language, Reasoning & Planning (ATLAS)                   |
| **Crítica de design**       | Design Critic — avaliação formal contra restrições e linguagem de design       |
| **Execução**                | Adapters NEXUS → Rhino, Grasshopper, engines futuros                           |
| **Plataforma**              | Event bus, autenticação, observabilidade, jobs assíncronos, multi-tenant       |
| **Integração**              | REST API, eventos de domínio, webhooks (futuro), plugins                       |

### 6.3 Motores cognitivos (visão arquitectural)

| Motor             | Papel                                                              |
| ----------------- | ------------------------------------------------------------------ |
| **ATLAS**         | Raciocínio e conhecimento — Project Brain, Knowledge Model, Intent |
| **ORION**         | Orquestração e planeamento                                         |
| **Design Critic** | Crítica formal de design                                           |
| **NEXUS**         | Ponte de execução geométrica                                       |
| **AI Gateway**    | Isolamento de provedores LLM/visão                                 |

---

## 7. Roadmap de produto

### 7.1 Fases de release (SemVer)

| Fase  | Nome             | Tag      | Foco de produto                                 | Status         |
| ----- | ---------------- | -------- | ----------------------------------------------- | -------------- |
| **1** | Foundation       | `v1.0.0` | Project Brain end-to-end (4 camadas)            | **Completo**   |
| **2** | Persistence      | `v1.1.0` | Dados sobrevivem a restart; PostgreSQL prod     | **Completo** * |
| **3** | Messaging        | `v1.2.0` | Eventos de domínio; desacoplamento inter-engine | **Próximo**    |
| **4** | Authentication   | `v1.3.0` | Multi-utilizador seguro; identidade verificada  | Planeado       |
| **5** | AI Orchestration | `v1.4.0` | Ingestão documental; enrichment via IA          | Planeado       |
| **6** | Observability    | `v1.5.0` | Logs, métricas, tracing                         | Planeado       |
| **7** | Production       | `v2.0.0` | Deploy produção; broker; 8 use cases REST       | Planeado       |

\* Release Git merge/tag pode estar pendente de execução operacional.

### 7.2 Sequência obrigatória

```
Foundation → Persistence → Messaging → Auth → AI → Observability → Production
```

**Insight de negócio:** a maior diferenciação de mercado (IA — Fase 5) **depende** de persistência, mensagens e autenticação.

### 7.3 Timeline estimada

~**24–32 semanas** da Fase 2 à `v2.0.0` (equipa única), conforme [Roadmap Executive Summary](ROADMAP_EXECUTIVE_SUMMARY.md).

---

## 8. Objetivos da versão 1.2.0 (Fase 3 — Messaging)

**Release alvo:** `v1.2.0` · **Sprint 3**

### 8.1 Objetivos de produto

| ID      | Objetivo                                                   | Valor para o utilizador                                       |
| ------- | ---------------------------------------------------------- | ------------------------------------------------------------- |
| O-12-01 | Publicar eventos de domínio após persistência bem-sucedida | Outros subsistemas reagem a mudanças do projeto em tempo real |
| O-12-02 | Desacoplar engines via event bus in-process                | Evolução independente de ATLAS, ORION, Design Critic          |
| O-12-03 | Provar fluxo ponta-a-ponta: use case → evento → subscriber | Confiança para integrações externas e plugins                 |
| O-12-04 | Manter domínio livre de frameworks (FastAPI, broker)       | Integridade arquitectural de longo prazo                      |

### 8.2 Entregáveis técnicos

| Entregável                        | Descrição                                         |
| --------------------------------- | ------------------------------------------------- |
| Port `DomainEventPublisher`       | Contrato na camada de aplicação                   |
| Adapter event bus in-process      | Implementação infraestrutura                      |
| Dispatch pós-`save()`             | Use cases publicam eventos do agregado            |
| Outbox transacional (condicional) | ADR-0030 se atomicidade persist + publish exigida |
| Teste de integração               | Subscriber recebe `ProjectBrainCreated`           |
| `SPRINT_3_VALIDATION.md`          | Relatório de validação de sprint                  |

### 8.3 ADRs esperados

| ADR          | Papel                                                         |
| ------------ | ------------------------------------------------------------- |
| **ADR-0029** | Padrão de publicação de eventos (obrigatório antes de código) |
| **ADR-0030** | Transactional outbox (condicional)                            |
| ADR-0013     | Implementação — comunicação event-driven inter-engine         |

### 8.4 Critérios de conclusão v1.2.0

- [ ] Todos os eventos de domínio da Fase 1 publicáveis após use cases de escrita
- [ ] Pelo menos um subscriber recebe evento em teste de integração
- [ ] Zero imports de FastAPI ou broker SDK em domain/application
- [ ] `make ci` verde; relatório Sprint 3 aprovado
- [ ] Tag `v1.2.0` aplicada

---

## 9. Riscos

### 9.1 Riscos de produto

| ID    | Risco                                                     | Prob. | Impacto | Mitigação                                        |
| ----- | --------------------------------------------------------- | ----- | ------- | ------------------------------------------------ |
| RP-01 | Mercado percebe produto como “mais um plugin Grasshopper” | Média | Alto    | Messaging + posicionamento knowledge-first       |
| RP-02 | Time-to-value longo antes da Fase 5 (IA)                  | Alta  | Médio   | Releases incrementais; pilotos com API REST v1.1 |
| RP-03 | Escritórios não adoptam registo formal de decisões        | Média | Alto    | UX futura; workflow gatekeeper; integração CAD   |
| RP-04 | Concorrentes com IA generativa “instantânea”              | Alta  | Médio   | Diferencial de rastreabilidade e autoria         |

### 9.2 Riscos técnicos

| ID    | Risco                                      | Prob. | Impacto | Mitigação                          |
| ----- | ------------------------------------------ | ----- | ------- | ---------------------------------- |
| RT-01 | Inconsistência dual-write (DB + event bus) | Média | Crítico | ADR-0030 outbox                    |
| RT-02 | Scope creep para messaging distribuído     | Média | Alto    | In-process first; broker na Fase 7 |
| RT-03 | Atraso em auth bloqueia pilotos multi-user | Média | Alto    | Roadmap Fase 4 priorizada pós-v1.2 |
| RT-04 | Custo/latência LLM sem limites (Fase 5)    | Média | Alto    | AI Gateway com rate limits         |
| RT-05 | Dívida estrutural ADR-0019–0023            | Média | Médio   | Fase 7 dedicada                    |

### 9.3 Riscos operacionais

| ID    | Risco                               | Prob. | Impacto | Mitigação                           |
| ----- | ----------------------------------- | ----- | ------- | ----------------------------------- |
| RO-01 | Release Git incompleto (tag v1.1.0) | Média | Médio   | RELEASE_EXECUTION_PLAN              |
| RO-02 | Sem remote/protection em `main`     | Alta  | Alto    | Repository Release Guide v2.0       |
| RO-03 | Documentação desalinhada do código  | Baixa | Médio   | IMPLEMENTATION_VERSION + docs-check |

---

## 10. Critérios de sucesso

### 10.1 Sucesso da visão de produto (horizonte 24 meses)

| Critério  | Definição de sucesso                                                               |
| --------- | ---------------------------------------------------------------------------------- |
| **CS-01** | Escritório piloto usa Project Brain como fonte única de verdade em ≥1 projeto real |
| **CS-02** | Decisões e restrições consultáveis via API com rastreabilidade completa            |
| **CS-03** | Ingestão documental com enrichment IA e revisão humana operacional                 |
| **CS-04** | Integração Grasshopper/Rhino consome estado do Project Brain (não o inverso)       |
| **CS-05** | Plataforma em produção (`v2.0.0`) com SLA, observabilidade e rollback              |

### 10.2 Sucesso por release

| Release    | Critério mínimo                                           |
| ---------- | --------------------------------------------------------- |
| **v1.1.0** | Persistência durável; REST create/get sobrevive restart   |
| **v1.2.0** | Eventos de domínio publicados e consumidos por subscriber |
| **v1.3.0** | Endpoints protegidos; identidade verificada               |
| **v1.4.0** | Pipeline ingestão documental E2E com IA gateway           |
| **v2.0.0** | Deploy staging/prod; 8 use cases REST; jobs assíncronos   |

---

## 11. Indicadores (KPIs)

### 11.1 Produto

| Indicador   | Definição                                     | Meta v2.0   | Frequência  |
| ----------- | --------------------------------------------- | ----------- | ----------- |
| **KPI-P01** | Projetos activos com Project Brain persistido | ≥ 3 pilotos | Mensal      |
| **KPI-P02** | Decisões registadas por projeto (média)       | ≥ 10        | Por projeto |
| **KPI-P03** | Documentos ingeridos por projeto              | ≥ 5         | Por projeto |
| **KPI-P04** | Taxa de adopção workflow (stages avançados)   | ≥ 60%       | Trimestral  |
| **KPI-P05** | NPS escritórios piloto                        | ≥ 40        | Semestral   |

### 11.2 Engenharia

| Indicador   | Definição                        | Meta                         | Frequência  |
| ----------- | -------------------------------- | ---------------------------- | ----------- |
| **KPI-E01** | Testes automatizados (regressão) | ≥ 200; 0 failures            | Por release |
| **KPI-E02** | Cobertura infraestrutura crítica | ≥ 90%                        | Por sprint  |
| **KPI-E03** | Tempo `make ci`                  | < 3 min                      | Por sprint  |
| **KPI-E04** | ADRs Accepted antes de código    | 100% features arquitecturais | Por sprint  |
| **KPI-E05** | Releases SemVer no prazo         | ±1 sprint do roadmap         | Trimestral  |

### 11.3 Operações (pós v2.0)

| Indicador   | Definição                          | Meta     | Frequência    |
| ----------- | ---------------------------------- | -------- | ------------- |
| **KPI-O01** | Disponibilidade API (staging/prod) | ≥ 99.5%  | Mensal        |
| **KPI-O02** | MTTR incidentes P1                 | < 4 h    | Por incidente |
| **KPI-O03** | Tempo rollback release             | < 30 min | Por drill     |
| **KPI-O04** | Latência P95 API (read)            | < 200 ms | Semanal       |

---

## 12. Visão para v2.0.0

### 12.1 Declaração de visão v2.0

**PE AI Studio v2.0** é a **primeira plataforma production-ready** de inteligência arquitetônica: multi-utilizador, observável, assíncrona e capaz de orquestrar conhecimento, decisões, ingestão documental assistida por IA e notificação event-driven — com **Project Brain** como agregado central e caminho de evolução para um segundo bounded context piloto.

### 12.2 Capacidades v2.0

| Dimensão            | Estado alvo v2.0                                                       |
| ------------------- | ---------------------------------------------------------------------- |
| **API**             | 8/8 use cases Project Brain expostos via REST                          |
| **Persistência**    | PostgreSQL produção; migrations automatizadas                          |
| **Mensagens**       | Broker (Redis/RabbitMQ) + workers para jobs longos                     |
| **Autenticação**    | JWT/API key; OpenAPI security scheme                                   |
| **IA**              | Gateway operacional; ingestão com gate de revisão humana               |
| **Observabilidade** | OpenTelemetry; logging estruturado                                     |
| **Plataforma**      | Bootstrap (`src/bootstrap/`); config YAML; ADR-0019–0023 implementados |
| **Qualidade**       | docs-check blocking; architecture tests; coverage thresholds CI        |
| **Deploy**          | Guia produção; runbook PostgreSQL; staging validado                    |
| **Expansão**        | 1 BC piloto além de Project Brain (1 use case)                         |

### 12.3 O que v2.0 **não** é

- Plataforma multi-tenant SaaS completa (pode ser v2.x+).
- Knowledge graph / vector store em produção (post v2.0).
- NEXUS/ORION engines completos (piloto limitado).
- Substituto de BIM authoring tools.

### 12.4 Horizonte pós-v2.0 (v2.x → v3.0)

| Direcção                   | Descrição                                          |
| -------------------------- | -------------------------------------------------- |
| **Knowledge Model BC**     | Grafo de conhecimento + embeddings (ADR-0005/0006) |
| **Engines completos**      | ORION, Design Critic, NEXUS em produção            |
| **Multi-escritório**       | Studio Brain como agregado firma                   |
| **Marketplace de plugins** | Subscribers e adapters de terceiros                |
| **Compliance enterprise**  | SOC2, GDPR, audit logs imutáveis                   |

---

## 13. Governança da visão

| Regra                       | Descrição                                                           |
| --------------------------- | ------------------------------------------------------------------- |
| **Constitution**            | Inviolável — qualquer feature que viole os 5 princípios é rejeitada |
| **Architecture v1.0**       | Congelada — mudanças via ADR + aprovação CTO                        |
| **Roadmap 2.0**             | Sequência de fases obrigatória — sem saltos                         |
| **Revisão deste documento** | A cada major release ou alteração estratégica de mercado            |

---

## 14. Referências

| Documento                                                        | Papel                              |
| ---------------------------------------------------------------- | ---------------------------------- |
| [00_Constitution.md](00_Constitution.md)                         | Princípios invioláveis             |
| [Software_Architecture_Bible.md](Software_Architecture_Bible.md) | Especificação arquitectural v1.0   |
| [ROADMAP_2_0.md](ROADMAP_2_0.md)                                 | Roadmap de implementação detalhado |
| [ROADMAP_EXECUTIVE_SUMMARY.md](ROADMAP_EXECUTIVE_SUMMARY.md)     | Resumo executivo                   |
| [RELEASE_MANIFEST_v1.1.0.md](RELEASE_MANIFEST_v1.1.0.md)         | Estado release actual              |
| [GOVERNANCE.md](GOVERNANCE.md)                                   | Processo RFC → ADR → Implementação |

---

## Histórico do Documento

| Versão | Data       | Alterações                                           |
| ------ | ---------- | ---------------------------------------------------- |
| 1.0    | 2026-07-23 | Visão de produto inicial — Software Architect Sénior |
