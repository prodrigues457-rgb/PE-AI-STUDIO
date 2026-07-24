# PE AI Studio — Engineering Decision Records (EDR)

## Padrão Oficial de Decisões de Engenharia

## Document Control

| Field                     | Value                                                  |
| ------------------------- | ------------------------------------------------------ |
| **Standard ID**           | EDR-STD-PEAI-2026                                      |
| **Version**               | 1.0                                                    |
| **Status**                | **Active — Mandatory Standard**                        |
| **Architecture Baseline** | v1.2 (frozen)                                          |
| **Owner**                 | **CTO**                                                |
| **Co-owners**             | VP Engineering · Distinguished Engineer                |
| **Last Reviewed**         | 2026-07-23                                             |
| **Audience**              | Toda a equipa de engenharia                            |
| **Template**              | [templates/EDR_TEMPLATE.md](templates/EDR_TEMPLATE.md) |
| **Registry**              | [edr/README.md](../../edr/README.md)                   |

**Autoridade:** Este documento define o **padrão oficial de Engineering Decision Records (EDR)** do PE AI Studio. Complementa [ADRs](../../adr/README.md) (decisões arquitecturais) sem os substituir. Opera sob [ENGINEERING_OS.md](../ENGINEERING_OS.md) e [GOVERNANCE.md](../GOVERNANCE.md).

> **Regra de ouro:** **ADR ≠ EDR.** Se a decisão muda _o que o sistema é_ → ADR. Se muda _como implementamos_ dentro dos limites arquitecturais → EDR.

---

# 1. Objetivo

## 1.1 Propósito

Os **Engineering Decision Records (EDR)** documentam **decisões de engenharia** tomadas durante a implementação — escolhas de bibliotecas, ferramentas, configuração, pipelines, providers, padrões de código operacional e detalhes de infraestrutura — que **não alteram** boundaries arquitecturais congelados (Architecture v1.2).

Objectivos:

1. **Traceability** — toda escolha técnica material tem origem documentada (Constitution §3).
2. **Onboarding** — novos engenheiros entendem _porque_ Redis, pgvector, ou Ruff — não só _que_ existem.
3. **Review discipline** — decisões de engenharia passam por review antes de merge quando obrigatório.
4. **Rollback clarity** — plano de rollback documentado antes da implementação.
5. **Separation of concerns** — ADRs permanecem lean (estrutura); EDRs capturam detalhe operacional.

## 1.2 Quando utilizar ADR

Utilize **ADR** quando a decisão:

| Trigger ADR                                             | Exemplo PE AI Studio                |
| ------------------------------------------------------- | ----------------------------------- |
| Cria ou altera **bounded context**                      | Novo BC Knowledge Model             |
| Define **camadas**, **boundaries**, **ports placement** | Ports em `domain/ports/` (ADR-0027) |
| Introduz **padrão arquitectural** novo                  | Outbox pattern (ADR-0030)           |
| Altera **contrato de domínio** ou agregados             | Novo aggregate root                 |
| Define **comunicação entre engines**                    | Event-driven EDA (ADR-0013)         |
| Altera **frozen boundary** Architecture v1.2            | Qualquer mudança Bible v1.0         |
| Isola ou expõe **capability de plataforma**             | AI Gateway isolation (ADR-0014)     |
| Estratégia de **auth** a nível de plataforma            | JWT strategy (ADR-0031)             |

**Processo ADR:** RFC → Discussão → **Accepted** → Implementação.  
**Localização:** `adr/NNNN-{slug}.md` · [adr/README.md](../../adr/README.md)

## 1.3 Quando utilizar EDR

Utilize **EDR** quando a decisão:

| Trigger EDR                                             | Exemplo PE AI Studio                          |
| ------------------------------------------------------- | --------------------------------------------- |
| Escolhe **biblioteca/framework** dentro de boundary ADR | PyJWT vs python-jose                          |
| Define **versão** ou **config** de stack aprovada       | OpenTelemetry SDK 1.x + OTLP                  |
| Detalha **implementação** de ADR Accepted               | pgvector vs Pinecone (ADR-0006 permite infra) |
| Altera **pipeline CI/CD** material                      | PostgreSQL service em GHA                     |
| Introduce **ferramenta** de dev/test/obs                | mutmut, k6, Ruff                              |
| Define **provider concreto**                            | OpenAI GPT-4o-mini                            |
| Padrão **operacional**                                  | Structured logging format                     |
| **Refactoring** estratégico multi-módulo                | Extract event serialization ACL               |
| **Performance tuning** com trade-off estrutural local   | Connection pool sizing                        |
| **Rollback plan** para mudança de engenharia            | Redis → in-memory fallback                    |

**Processo EDR:** Problema → Discussão → **Approved** → Implementação → **Implemented**.  
**Localização:** `edr/NNNN-{slug}.md` · [edr/README.md](../../edr/README.md)

## 1.4 Diferenças ADR vs EDR

| Dimensão             | ADR                                                | EDR                                                                               |
| -------------------- | -------------------------------------------------- | --------------------------------------------------------------------------------- |
| **Escopo**           | Arquitectura — estrutura, boundaries, capabilities | Engenharia — implementação, tooling, config                                       |
| **Autoridade**       | CTO + Chief Architect para frozen boundaries       | Tech Lead + Owner; CTO se custo/segurança material                                |
| **Estados**          | Proposed · Accepted · Deprecated · Superseded      | Proposed · Approved · Implemented · Deprecated · Superseded · Rejected · Archived |
| **Imutabilidade**    | Texto Accepted imutável — supersede only           | Texto Approved imutável — supersede via novo EDR                                  |
| **Gate merge**       | ADR Accepted **antes** de código arch              | EDR Approved **antes** de código se obrigatório (§6)                              |
| **Audiência**        | Arquitectos, CTO, leads                            | Developers, platform, SRE, QA                                                     |
| **Referência Bible** | Obrigatória                                        | Opcional — referencia ADR pai                                                     |
| **Exemplo**          | "Domain events via outbox"                         | "Alembic revision naming + postgres CI image"                                     |

## 1.5 Responsabilidades

| Papel                   | ADR                               | EDR                                           |
| ----------------------- | --------------------------------- | --------------------------------------------- |
| **Author**              | Architect / Senior Engineer       | Engineer / Tech Lead                          |
| **Reviewer**            | Chief Architect                   | Tech Lead + specialist (Platform/Security/AI) |
| **Approver**            | Chief Architect (+ CTO se frozen) | Tech Lead (+ VP Eng se custo > threshold)     |
| **Implementer**         | Team                              | Author ou assignee                            |
| **Validator**           | Architecture Review               | Owner — status → Implemented                  |
| **Registry maintainer** | Architect                         | Distinguished Engineer                        |

---

# 2. Ciclo de Vida

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Approved: Review pass
    Proposed --> Rejected: Review fail
    Approved --> Implemented: PR merged + validation
    Implemented --> Deprecated: Still used, not recommended
    Implemented --> Superseded: New EDR replaces
    Deprecated --> Archived: No runtime usage
    Superseded --> Archived: Historical only
    Rejected --> Archived
    Archived --> [*]
```

## 2.1 Proposed

| Campo           | Definição                                                                  |
| --------------- | -------------------------------------------------------------------------- |
| **Objectivo**   | Capturar problema, alternativas e draft de decisão para discussão          |
| **Responsável** | Author (Engineer)                                                          |
| **Entrada**     | Problema identificado; ADR pai identificado se aplicável; alternativas ≥ 2 |
| **Saída**       | Review agendado; stakeholders Consulted; draft completo no template        |

## 2.2 Approved

| Campo           | Definição                                                                                 |
| --------------- | ----------------------------------------------------------------------------------------- |
| **Objectivo**   | Decisão ratificada — autoriza implementação                                               |
| **Responsável** | Approver (Tech Lead)                                                                      |
| **Entrada**     | EDR Proposed completo; review técnico; critérios de decisão preenchidos; riscos mitigados |
| **Saída**       | PR de implementação pode referenciar EDR; texto Approved **imutável**                     |

**Critérios de aprovação:**

- [ ] Não viola Constitution nem ADR Accepted
- [ ] Alternativas documentadas com trade-offs
- [ ] Plano rollback definido
- [ ] Owner e sprint assignados
- [ ] Security/Platform review se tipo aplicável

## 2.3 Implemented

| Campo           | Definição                                                      |
| --------------- | -------------------------------------------------------------- |
| **Objectivo**   | Decisão reflectida no código e validada                        |
| **Responsável** | Owner                                                          |
| **Entrada**     | PR merged; testes verdes; docs actualizados; métricas baseline |
| **Saída**       | Index actualizado; equipa informada; KPIs tracked              |

## 2.4 Deprecated

| Campo           | Definição                                                                  |
| --------------- | -------------------------------------------------------------------------- |
| **Objectivo**   | Decisão ainda presente no runtime mas **não recomendada** para código novo |
| **Responsável** | Owner + Tech Lead                                                          |
| **Entrada**     | Substituto identificado; migration path definido; sunset date              |
| **Saída**       | Warnings em docs; lint/CI advisory se aplicável                            |

## 2.5 Superseded

| Campo           | Definição                                              |
| --------------- | ------------------------------------------------------ |
| **Objectivo**   | EDR substituído por decisão mais recente               |
| **Responsável** | Author do novo EDR                                     |
| **Entrada**     | Novo EDR Approved referenciando `Supersedes: EDR-NNNN` |
| **Saída**       | EDR antigo status → Superseded; link bidireccional     |

## 2.6 Rejected

| Campo           | Definição                                                          |
| --------------- | ------------------------------------------------------------------ |
| **Objectivo**   | Alternativa descartada com razão documentada — evita re-litigation |
| **Responsável** | Reviewer                                                           |
| **Entrada**     | Review concluído; decisão não aprovada                             |
| **Saída**       | Razão de rejeição no Histórico; → Archived após 90 dias            |

## 2.7 Archived

| Campo           | Definição                                                                          |
| --------------- | ---------------------------------------------------------------------------------- |
| **Objectivo**   | Registo histórico — sem acção pendente                                             |
| **Responsável** | Registry maintainer                                                                |
| **Entrada**     | Superseded + migration complete; ou Rejected > 90 dias; ou Deprecated + zero usage |
| **Saída**       | Mantido para audit; removido de dashboards activos                                 |

---

# 3. Template Oficial

Template completo: **[templates/EDR_TEMPLATE.md](templates/EDR_TEMPLATE.md)**

Campos obrigatórios:

| Campo                      | Obrigatório  | Descrição                           |
| -------------------------- | ------------ | ----------------------------------- |
| **EDR ID**                 | Sim          | `EDR-NNNN` — sequencial append-only |
| **Título**                 | Sim          | Imperativo, ≤ 80 chars              |
| **Status**                 | Sim          | Lifecycle state                     |
| **Data**                   | Sim          | ISO 8601                            |
| **Sprint**                 | Sim          | Sprint MEP + release target         |
| **Owner**                  | Sim          | Accountable pós-Approved            |
| **Autores**                | Sim          | Quem redigiu                        |
| **Revisores**              | Sim          | Quem auditou                        |
| **Tipo**                   | Sim          | Categoria §4                        |
| **Contexto**               | Sim          | Background técnico                  |
| **Problema**               | Sim          | Pain point específico               |
| **Alternativas avaliadas** | Sim          | ≥ 2 opções                          |
| **Critérios de decisão**   | Sim          | Weighted criteria                   |
| **Decisão**                | Sim          | Statement claro                     |
| **Justificativa**          | Sim          | Link critérios → decisão            |
| **Trade-offs**             | Sim          | Gains vs costs                      |
| **Riscos**                 | Sim          | Com mitigação                       |
| **Impactos**               | Sim          | Código, CI, ops, custo              |
| **Arquivos afetados**      | Sim          | Paths ou globs                      |
| **Dependências**           | Sim          | ADR, EDR, issues, infra             |
| **Plano de implementação** | Sim          | Steps + owners                      |
| **Plano de rollback**      | Sim          | Cenários + tempo                    |
| **Métricas**               | Sim          | Baseline + target                   |
| **KPIs impactados**        | Sim          | KPI-XX references                   |
| **Links ADR**              | Se aplicável | ADR pai                             |
| **Links Issues**           | Se aplicável | GitHub issues                       |
| **Links PRs**              | Pós-merge    | PR numbers                          |
| **Histórico**              | Sim          | Audit trail                         |

**Naming file:** `edr/NNNN-{kebab-case-slug}.md`  
**Numbering:** Append-only — nunca reutilizar ID.

---

# 4. Tipos de EDR

| Tipo                | Quando utilizar                                | Reviewer especial    | Exemplo                |
| ------------------- | ---------------------------------------------- | -------------------- | ---------------------- |
| **Infraestrutura**  | VMs, containers, networking, storage           | Platform/SRE         | Multi-stage Dockerfile |
| **Banco de Dados**  | Drivers, pools, extensions, migrations tooling | Platform + Tech Lead | pgvector, psycopg pool |
| **Performance**     | Caching, indexing, batching, connection limits | Platform             | Redis cache TTL        |
| **Observabilidade** | Logging, metrics, tracing, exporters           | SRE                  | OpenTelemetry OTLP     |
| **Segurança**       | Auth libs, crypto, secrets tooling, audit      | Security Champion    | PyJWT config           |
| **IA**              | LLM provider, model selection, retry, cost     | AI Lead              | OpenAI GPT-4o-mini     |
| **Embeddings**      | Model, dimensions, batch, normalization        | AI Lead              | text-embedding-3-small |
| **RAG**             | Chunking, retrieval, reranking, eval harness   | AI Lead + QA         | Chunk size 512 tokens  |
| **Gateway**         | AI gateway wiring, middleware, routing         | AI Lead + Architect  | Fallback chain order   |
| **Caching**         | Cache layer, invalidation, TTL                 | Platform             | Redis vs in-memory     |
| **Mensageria**      | Bus impl, serialization, DLQ config            | Architect + Platform | Handler registry       |
| **Integrações**     | External APIs, webhooks, SDK versions          | Tech Lead            | OpenAI SDK pin         |
| **CI/CD**           | Workflows, runners, gates, artifacts           | Platform             | GHA postgres service   |
| **DevOps**          | Deploy, helm, terraform modules                | Platform/SRE         | Staging CD trigger     |
| **Cloud**           | AWS/GCP/Azure service selection                | Platform + CTO       | S3 vs GCS backups      |
| **APIs**            | Versioning, pagination, error format impl      | Tech Lead            | RFC7807 error body     |
| **Frameworks**      | FastAPI patterns, SQLAlchemy config            | Tech Lead            | Depends() auth pattern |
| **Bibliotecas**     | Dependency add/upgrade/remove                  | Tech Lead            | pydantic v2            |
| **Ferramentas**     | Lint, format, IDE, codegen                     | Distinguished Eng    | Ruff adoption          |
| **Build**           | Packaging, wheels, docker build                | Platform             | uv vs pip              |
| **Deployment**      | Blue/green, health checks, probes              | SRE                  | `/ready` probe design  |
| **Testing**         | Test frameworks, markers, mutation, load       | Test Architect       | mutmut scope           |
| **Refactoring**     | Multi-file refactor strategy                   | Tech Lead            | ACL extract            |
| **Outros**          | Não encaixa acima — justificar                 | Tech Lead            | —                      |

**Regra:** um EDR tem **um tipo primário**. Tipos secundários referenciados em Impactos.

---

# 5. Fluxo Oficial

```mermaid
flowchart TD
    P[1. Problema identificado]
    D[2. Discussão técnica]
    E[3. EDR Proposed]
    R[4. Review]
    A{5. Aprovação?}
    I[6. Implementação]
    V[7. Validação]
    C[8. Encerramento Implemented]
    X[Rejected / Archived]

    P --> D --> E --> R --> A
    A -->|Sim| I --> V --> C
    A -->|Não| X
    V -->|Fail| I
```

| Fase                 | Actividades                                  | Artefactos         | Gate               |
| -------------------- | -------------------------------------------- | ------------------ | ------------------ |
| **1. Problema**      | Issue/ticket; spike se necessário; ADR check | GitHub Issue       | DoR task           |
| **2. Discussão**     | Slack/PR comment/RFC curto; alternativas     | Meeting notes      | ≥ 2 alternativas   |
| **3. EDR**           | Author preenche template; Status: Proposed   | `edr/NNNN-*.md` PR | Template complete  |
| **4. Review**        | Tech Lead + specialist audit                 | Review comments    | Checklist §3       |
| **5. Aprovação**     | Status → Approved; merge EDR PR              | Approved EDR       | Não viola ADR      |
| **6. Implementação** | Code PR referencia `EDR-NNNN`                | Feature PR         | EDR Approved first |
| **7. Validação**     | Tests, metrics, docs                         | CI green           | DoD                |
| **8. Encerramento**  | Status → Implemented; index update           | Registry           | Owner sign-off     |

**SLA interno (target):**

| Fase                   | Target         |
| ---------------------- | -------------- |
| Proposed → Approved    | ≤ 3 dias úteis |
| Approved → Implemented | ≤ 1 sprint     |
| Review turnaround      | ≤ 24h          |

---

# 6. Critérios Obrigatórios

EDR é **obrigatório** (Approved antes de merge) quando:

## 6.1 Matriz de obrigatoriedade

| Trigger                                                  | Tipo EDR        | Exemplo                    |
| -------------------------------------------------------- | --------------- | -------------------------- |
| Troca ou adição de **biblioteca** core (ORM, HTTP, auth) | Bibliotecas     | SQLAlchemy 1.x → 2.x       |
| Mudança de **banco** ou **driver**                       | Banco de Dados  | asyncpg adoption           |
| Introdução de **Redis** ou cache distribuído             | Caching         | Session store              |
| Troca de **ORM** ou estratégia persistence               | Banco de Dados  | —                          |
| Mudança de **provider IA**                               | IA              | OpenAI → Azure OpenAI      |
| Mudança de **modelo embeddings**                         | Embeddings      | ada-002 → text-embedding-3 |
| Mudança de **Event Bus** implementation                  | Mensageria      | InProcess → RabbitMQ       |
| Mudança de **pipeline CI** material                      | CI/CD           | Add postgres service       |
| Mudança de **autenticação** library/config               | Segurança       | JWT library swap           |
| Mudança de **infraestrutura** deploy                     | DevOps/Cloud    | Docker base image          |
| Mudança de **observabilidade** stack                     | Observabilidade | OTel exporter              |
| Nova **ferramenta** blocking em CI                       | Ferramentas     | Ruff replaces flake8       |
| **Load/stress** tooling adoption                         | Testing         | k6 introduction            |
| **Mutation testing** tooling                             | Testing         | mutmut baseline            |
| **Vector store** technology                              | RAG/Embeddings  | pgvector                   |
| **Message broker** selection                             | Mensageria      | RabbitMQ vs Kafka          |
| Dependency **major version** bump                        | Bibliotecas     | pydantic v1 → v2           |
| **Secrets manager** integration                          | Segurança       | Vault vs env               |
| **Refactoring** > 5 módulos                              | Refactoring     | ACL extraction             |
| Custo recorrente **> €500/mês**                          | Cloud/Infra     | Managed Redis              |

## 6.2 Quando EDR é recomendado (não blocking)

- Minor dependency patch (semver patch)
- Config tuning sem behavior change
- Test fixture patterns
- Internal helper extraction < 3 files

## 6.3 Quando escalar para ADR

Se durante redacção do EDR a decisão **cruza boundary arquitectural** → **parar EDR** → abrir ADR.

**Exemplo:** EDR "usar Redis" → se Redis passa a ser source of truth de eventos → **ADR** (messaging strategy).

---

# 7. Relação com Architecture Governance

```mermaid
flowchart TB
    CONST[Constitution]
    EOS[Engineering OS]
    GOV[GOVERNANCE]
    ADR[ADRs]
    EDR[EDRs]
    QG[Quality Gates]
    MEP[Master Program]
    SPRINT[Sprint Factory]
    REL[Release Train]

    CONST --> EOS
    EOS --> GOV
    GOV --> ADR
    ADR --> EDR
    EDR --> QG
    MEP --> SPRINT
    SPRINT --> EDR
    EDR --> REL
    QG --> REL
```

| Documento                                                          | Relação com EDR                                                          |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| **[Constitution](../00_Constitution.md)**                          | EDR **nunca** viola invioláveis (authorship, AI assists)                 |
| **[Engineering OS](../ENGINEERING_OS.md)**                         | EDR opera no fluxo Git/Review; checklists referenciam EDR ID             |
| **[GOVERNANCE](../GOVERNANCE.md)**                                 | Hierarquia: ADR > EDR; conflict → ADR wins                               |
| **[ADRs](../../adr/README.md)**                                    | EDR **implementa** ADR; must link ADR pai; cannot contradict Accepted    |
| **[Quality Gates Registry](QUALITY_GATES_REGISTRY.md)**            | EDR pode activar gate (ex. OTel → QG-17); implementation must pass gates |
| **[Master Program](../MASTER_PROGRAM.md)**                         | Sprints pre-definem EDRs esperados; KPIs tracked                         |
| **[Sprint Factory](../sprints/factory/)**                          | Tasks podem exigir EDR Approved como DoR                                 |
| **[Release Train](../MASTER_PROGRAM.md#part-v--release-strategy)** | Release notes listam EDRs Implemented no cycle                           |

**PR convention:**

```
feat(infrastructure): add pgvector migration [EDR-0002]
```

**Branch convention (optional):**

```
edr/0002-pgvector-adoption
feature/km-pgvector-embeddings  # implementation after EDR approved
```

---

# 8. Exemplos Completos

Dez EDRs reais alinhados ao Master Engineering Program (v1.2→v2.0). Documentos completos em `edr/`:

| ID           | Título                                            | Tipo            | Sprint | Status      | Ficheiro                                                                               |
| ------------ | ------------------------------------------------- | --------------- | ------ | ----------- | -------------------------------------------------------------------------------------- |
| **EDR-0001** | Adoção do OpenTelemetry SDK e OTLP Exporter       | Observabilidade | S10    | Approved    | [0001-adoption-opentelemetry.md](../../edr/0001-adoption-opentelemetry.md)             |
| **EDR-0002** | Extensão pgvector para embeddings Knowledge Model | Embeddings      | S8     | Approved    | [0002-pgvector-extension.md](../../edr/0002-pgvector-extension.md)                     |
| **EDR-0003** | Redis para cache e rate-limit state AI Gateway    | Caching         | S11    | Approved    | [0003-redis-cache-rate-limit.md](../../edr/0003-redis-cache-rate-limit.md)             |
| **EDR-0004** | InProcessEventBus com Handler Registry            | Mensageria      | S4     | Implemented | [0004-inprocess-event-bus-registry.md](../../edr/0004-inprocess-event-bus-registry.md) |
| **EDR-0005** | PostgreSQL Service Container em GitHub Actions    | CI/CD           | S3     | Implemented | [0005-postgresql-github-actions-ci.md](../../edr/0005-postgresql-github-actions-ci.md) |
| **EDR-0006** | OpenAI como provider LLM inicial com retry httpx  | IA              | S7     | Approved    | [0006-openai-llm-provider.md](../../edr/0006-openai-llm-provider.md)                   |
| **EDR-0007** | text-embedding-3-small como modelo default        | Embeddings      | S8     | Approved    | [0007-text-embedding-3-small.md](../../edr/0007-text-embedding-3-small.md)             |
| **EDR-0008** | PyJWT para validação JWT na presentation layer    | Segurança       | S5     | Approved    | [0008-pyjwt-validation.md](../../edr/0008-pyjwt-validation.md)                         |
| **EDR-0009** | Ruff como linter e formatter unificado            | Ferramentas     | S3     | Implemented | [0009-ruff-linter-formatter.md](../../edr/0009-ruff-linter-formatter.md)               |
| **EDR-0010** | mutmut para mutation testing domain baseline      | Testing         | S14    | Approved    | [0010-mutmut-mutation-testing.md](../../edr/0010-mutmut-mutation-testing.md)           |

---

# 9. KPIs

| KPI ID         | Métrica                      | Fórmula                                           | Target              | Owner             | Cadência |
| -------------- | ---------------------------- | ------------------------------------------------- | ------------------- | ----------------- | -------- |
| **EDR-KPI-01** | Tempo médio de aprovação     | avg(Approved_date − Proposed_date)                | **≤ 3 dias úteis**  | Tech Lead         | Sprint   |
| **EDR-KPI-02** | EDRs por Sprint              | count(EDR Approved/Implemented per sprint)        | 2–8 (healthy range) | TPM               | Sprint   |
| **EDR-KPI-03** | EDRs rejeitados              | count(Rejected) / count(Proposed)                 | **< 15%**           | Tech Lead         | Quarter  |
| **EDR-KPI-04** | Tempo médio de implementação | avg(Implemented − Approved)                       | **≤ 10 dias úteis** | Owner             | Sprint   |
| **EDR-KPI-05** | Decisões revertidas          | count(Superseded within 2 sprints of Implemented) | **< 5%**            | Distinguished Eng | Quarter  |
| **EDR-KPI-06** | EDR compliance rate          | PRs requiring EDR with linked EDR / total         | **100%**            | Platform          | Sprint   |
| **EDR-KPI-07** | Impacto qualidade            | Δ defect escape post major EDR                    | Neutral or ↓        | QA                | Release  |
| **EDR-KPI-08** | Rollback exercises           | count rollback plans tested / EDRs Implemented    | **≥ 80%** (S15+)    | SRE               | Release  |
| **EDR-KPI-09** | ADR-EDR linkage              | EDRs with ADR link / total requiring ADR          | **100%**            | Architect         | Sprint   |
| **EDR-KPI-10** | Stale Approved EDRs          | Approved > 1 sprint without Implementation        | **0**               | TPM               | Sprint   |

**Dashboard panel:** Engineering OS §36 — add "EDR Pipeline" row.

---

# 10. Boas Práticas, Anti-patterns, Erros e Recomendações

## 10.1 Boas práticas (20)

1. **Link ADR pai** sempre que EDR implementa decisão arquitectural.
2. **Duas alternativas mínimo** — incluir status quo como alternativa A.
3. **Decisão numa frase** testável no topo da secção Decisão.
4. **Rollback antes de merge** — plano escrito em Approved, não post-hoc.
5. **EDR PR separado** de implementation PR quando decisão é material.
6. **Referenciar EDR-ID** no Conventional Commit e PR title.
7. **Métricas baseline** capturadas antes da implementação.
8. **Owner único** accountable pós-Approved.
9. **Sprint assignado** — evitar Approved órfãos.
10. **Revisores especialistas** por tipo (Security, AI, Platform).
11. **Arquivos afectados** com paths exactos — não "vários ficheiros".
12. **Histórico** actualizado em cada transição de estado.
13. **Spike time-boxed** antes de EDR se incerteza alta (≤ 4h).
14. **Cost estimate** para decisões cloud/cache/AI.
15. **Validar Constitution** — checklist explícito em Review.
16. **Supersede pattern** — nunca editar Approved; novo EDR.
17. **Index README** actualizado no mesmo PR que Approved.
18. **Discussão assíncrona** documentada no EDR (links Slack/thread).
19. **Test plan** na secção Implementação.
20. **Encerramento formal** — status Implemented só após validation checklist.

## 10.2 Anti-patterns (20)

1. **ADR disfarçado de EDR** — mudança de boundary sem ADR.
2. **EDR post-merge** — documentar depois de implementar.
3. **EDR genérico** — "usar boas práticas" sem decisão concreta.
4. **Alternativa falsa** — straw man para forçar decisão preferida.
5. **Sem rollback** — "revert commit" não é plano.
6. **Owner difuso** — "a equipa" não é owner.
7. **Reutilizar EDR ID** — quebra audit trail.
8. **Editar texto Approved** — viola immutability.
9. **EDR por hype** — adoptar tech sem problema real.
10. **Ignorar custo** — Redis/LLM sem budget estimate.
11. **Single alternative** — só a opção preferida documentada.
12. **EDR encyclopedia** — documento > 500 linhas; split ou ADR.
13. **Sem link PR** — Implemented sem rastreio de código.
14. **Bypass review** — hotfix sem EDR quando obrigatório.
15. **Conflito ADR silencioso** — EDR contradiz ADR Accepted.
16. **Tipo errado** — Security decision tagged as Outros.
17. **Stale Proposed** — > 2 sprints sem acção → Rejected.
18. **Copy-paste vendor docs** — sem critérios PE AI Studio.
19. **EDR duplicado** — mesmo tema sem Supersedes link.
20. **Metrics vanity** — targets sem baseline medido.

## 10.3 Erros comuns (20)

1. Confundir config env com decisão — nem todo `.env` key precisa EDR.
2. Esquecer `edr/README.md` index update.
3. Não assignar revisor Security em EDR tipo Segurança.
4. Implementar antes de Approved em decisões obrigatórias.
5. Não referenciar sprint/release no metadata.
6. Plano rollback untested em produção-critical paths.
7. EDR em inglês inconsistente com metadata — pick one language per doc.
8. Links ADR quebrados após rename.
9. Não fechar EDR Implemented após merge.
10. Deprecation sem sunset date.
11. Supersede sem migration guide.
12. KPI impacto genérico — "melhora qualidade" sem KPI-ID.
13. Dependências blocking não resolvidas antes de Approved.
14. EDR para bugfix trivial one-liner.
15. Omitir trade-offs negativos.
16. Não envolver Platform em EDR CI/CD.
17. Não envolver AI Lead em EDR embeddings/RAG.
18. Assumir ADR-0006 autoriza Pinecone sem EDR de provider.
19. Merge EDR + implementation num PR gigante — review superficial.
20. Não escalar para ADR quando scope creep durante implementação.

## 10.4 Recomendações (20)

1. Manter **registry `edr/README.md`** como single source of truth.
2. Review EDRs em **Architecture Guild** bi-weekly (15 min slot).
3. Template copy: `cp docs/governance/templates/EDR_TEMPLATE.md edr/NNNN-slug.md`.
4. Label GitHub: `edr`, `edr-proposed`, `edr-approved`.
5. Sprint planning: identificar EDRs expected do factory pack.
6. Quarterly audit: EDR-KPI dashboard review com CTO.
7. Cross-link EDR ↔ TEST_MATRIX componentes afectados.
8. Para AI EDRs: incluir eval dataset reference.
9. Para CI EDRs: include workflow YAML snippet.
10. Para DB EDRs: include migration rollback SQL.
11. Use **RFC lightweight** (1-pager) antes de EDR complexo.
12. Archive Rejected EDRs — valor histórico para evitar re-debate.
13. Include **version pins** exactas (package==x.y.z).
14. Document **feature flags** para rollout gradual.
15. Pair Platform + Author em EDRs DevOps first time.
16. Add EDR section to Release Notes template.
17. Train onboarding: ADR vs EDR quiz (30 min).
18. Automate stale EDR detection in sprint close checklist.
19. Prefer **pgvector/Postgres** EDRs align with ADR-0006 infra layer.
20. Revisar EDR Standard at Sprint 6 close (post v1.3.0).

---

# Appendices

## A. Quick Start

```bash
# 1. Copy template
cp docs/governance/templates/EDR_TEMPLATE.md edr/0011-my-decision.md

# 2. Fill all sections; Status: Proposed

# 3. PR: edr/0011 + update edr/README.md

# 4. After Approved → implementation PR references EDR-0011
```

## B. Document History

| Version | Date       | Author | Changes                                             |
| ------- | ---------- | ------ | --------------------------------------------------- |
| 1.0     | 2026-07-23 | CTO    | Initial EDR Standard — 10 examples, lifecycle, KPIs |

## C. Related Documents

| Document       | Path                                                   |
| -------------- | ------------------------------------------------------ |
| EDR Template   | [templates/EDR_TEMPLATE.md](templates/EDR_TEMPLATE.md) |
| EDR Registry   | [edr/README.md](../../edr/README.md)                   |
| ADR Registry   | [adr/README.md](../../adr/README.md)                   |
| Engineering OS | [ENGINEERING_OS.md](../ENGINEERING_OS.md)              |

---

**Vigência:** Efectivo na publicação. Todo engenheiro PE AI Studio segue este padrão para decisões de engenharia materiais.
