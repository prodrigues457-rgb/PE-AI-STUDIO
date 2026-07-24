# Arquitetura da Plataforma de Inteligência Artificial — PE AI Studio

## Metadados do Documento

| Campo                         | Valor                                                 |
| ----------------------------- | ----------------------------------------------------- |
| **Versão**                    | 1.0                                                   |
| **Status**                    | Activo — design target v1.4+                          |
| **Tipo**                      | Arquitectura enterprise — AI Platform                 |
| **Arquitetura de referência** | v1.0                                                  |
| **Owner**                     | Enterprise Architecture / AI Platform                 |
| **Última revisão**            | 2026-07-23                                            |
| **Audiência**                 | C-level, ML/AI engineers, arquitectura, SRE, security |

**Referências:** [Cognitive Architecture](architecture/COGNITIVE_ARCHITECTURE.md) · [Knowledge Graph Architecture](architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) · [Memory Architecture](architecture/MEMORY_ARCHITECTURE.md) · [Reasoning Architecture](architecture/REASONING_ARCHITECTURE.md) · [Multi-Agent Orchestration Architecture](architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) · [PE AI Studio Operating System](architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) · [AI Cognitive Architecture](ai/AI_COGNITIVE_ARCHITECTURE.md) · [Context Engine](ai/CONTEXT_ENGINE.md) · [ADR-0014](../adr/0014-ai-gateway-isolation.md) · [Software Architecture Bible Ch. 22](Software_Architecture_Bible.md) · [ENGINES_CATALOG](ENGINES_CATALOG.md) · [Domain Model](DOMAIN_MODEL.md) · [Constitution](00_Constitution.md)

**Separação de concerns:** [Cognitive Architecture](architecture/COGNITIVE_ARCHITECTURE.md) define **como o sistema cognitivo integrado opera**. [Knowledge Graph Architecture](architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md) define **como o conhecimento é representado semanticamente**. [Memory Architecture](architecture/MEMORY_ARCHITECTURE.md) define **como a memória cognitiva adquire, consolida e evolui**. [Reasoning Architecture](architecture/REASONING_ARCHITECTURE.md) define **como o raciocínio produz decisões justificáveis**. [Multi-Agent Orchestration Architecture](architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) define **como agentes especializados colaboram e convergem**. [PE AI Studio Operating System](architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md) define **como a plataforma cognitiva executa de forma contínua e governada**. [AI_COGNITIVE_ARCHITECTURE.md](ai/AI_COGNITIVE_ARCHITECTURE.md) define **como a IA pensa** (processo). Este documento define **como a plataforma executa** (runtime).

**Princípio fundador:** A IA **assist**e — nunca **substitui** o arquitecto. Toda saída entra no domínio como **sugestão** com `confidence` + `source_references`; decisões e intents permanecem humanas (ADR-0015).

---

## 1. Visão e posicionamento

A **Plataforma de IA** do PE AI Studio não é um motor cognitivo nem bounded context. É a **camada de infraestrutura inteligente** que serve ATLAS, Design Critic, Genome e adapters — isolada do domínio por [ADR-0014](../adr/0014-ai-gateway-isolation.md).

```
┌─────────────────────────────────────────────────────────────┐
│  Bounded Contexts (domínio puro — zero LLM imports)         │
│  Project Brain · Knowledge Model · Intent · Design Critic   │
└───────────────────────────┬─────────────────────────────────┘
                            │ domain ports (infra impl)
┌───────────────────────────▼─────────────────────────────────┐
│  AI ADAPTERS (por BC) — KnowledgeIndexer, IntentDecomposer… │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│  AI GATEWAY — orquestração central                          │
│  Context Builder · Model Router · Memory · RAG · Telemetry   │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────▼─────────────────────────────────┐
│  PROVIDER LAYER — OpenAI · Anthropic · Google · …           │
└─────────────────────────────────────────────────────────────┘
```

**O que a plataforma NÃO faz:**

- Não possui verdade de negócio (Project Brain possui)
- Não emite domain events directamente (adapters traduzem)
- Não decide workflow, autoria ou geometria canónica
- Não substitui Knowledge Model / Knowledge Graph no domínio

---

## 2. Mapa de componentes

```mermaid
flowchart TB
    subgraph adapters [BC Infrastructure Adapters]
        KMI[KnowledgeIndexer]
        IDE[IntentDecomposer]
        DLI[DesignLanguageInterpreter]
        DCE[CritiqueEvaluator]
        GEX[GenomeExtractor]
    end

    subgraph gateway [AI Gateway Core]
        CB[Context Builder]
        PM[Prompt Manager]
        PV[Prompt Versioning]
        MR[Model Router]
        FR[Fallback Router]
        PO[Prompt Optimizer]
        CO[Cost Optimizer]
        CM[Conversation Memory]
        LTM[Long Term Memory Facade]
    end

    subgraph retrieval [Retrieval Layer]
        EMB[Embeddings Service]
        RAG[RAG Pipeline]
        KG[Knowledge Graph Client]
    end

    subgraph observe [Observability]
        TEL[Telemetry]
        OBS[AI Observability Dashboard]
    end

    subgraph providers [Provider Layer]
        OAI[OpenAI]
        ANT[Anthropic]
        GOO[Google]
        ORT[OpenRouter]
        KLI[Kling]
        NNB[Nano Banana]
        FUT[Future Providers]
    end

    adapters --> gateway
    CB --> EMB & RAG & KG & CM & LTM
    MR --> FR --> providers
    gateway --> TEL --> OBS
    PO -.-> PM
    CO -.-> MR
```

---

## 3. Catálogo de componentes

### 3.1 AI Gateway (orquestrador central)

| Atributo        | Valor                                                            |
| --------------- | ---------------------------------------------------------------- |
| **Pacote**      | `src/ai_gateway/`                                                |
| **Papel**       | Único ponto de saída para LLM/embeddings/multimodal              |
| **API interna** | `AIGateway.execute(task: AITask) -> AIResult`                    |
| **Regra**       | Nenhum módulo fora de `ai_gateway/` chama providers directamente |

**Responsabilidades:** composição de pipeline (context → prompt → route → call → validate → meter), políticas globais, secret management, request correlation.

---

### 3.2 Prompt Manager

| Atributo     | Valor                                                  |
| ------------ | ------------------------------------------------------ |
| **Pacote**   | `src/ai_gateway/prompts/`                              |
| **Formato**  | Templates `.yaml` / `.jinja2` — zero lógica de negócio |
| **Registry** | `PromptRegistry` — index por `task_type` + `version`   |

**Estrutura de template:**

```yaml
# prompts/knowledge/extract_items/v1.2.0.yaml
id: knowledge.extract_items
version: 1.2.0
task_type: KNOWLEDGE_EXTRACTION
model_profile: extraction_standard
system: |
    You extract structured knowledge from architectural documents...
user_template: |
    Project: {{ project_name }}
    Document chunk: {{ chunk_text }}
    Existing constraints: {{ constraint_summaries }}
output_schema: KnowledgeExtractionSchema.json
max_tokens: 4096
temperature: 0.1
```

**Operações:**

| Operação                       | Descrição                               |
| ------------------------------ | --------------------------------------- |
| `resolve(task_type, version?)` | Resolve template activo (semver ou pin) |
| `render(template, variables)`  | Injecção segura de variáveis            |
| `validate_output(raw, schema)` | JSON schema / structured output         |

---

### 3.3 Prompt Versioning

| Atributo       | Valor                                           |
| -------------- | ----------------------------------------------- |
| **Esquema**    | Semantic Versioning `MAJOR.MINOR.PATCH`         |
| **Storage**    | Git-tracked files + registry metadata           |
| **Activación** | Config por ambiente / `StudioId` / feature flag |

| Bump      | Quando                                    |
| --------- | ----------------------------------------- |
| **MAJOR** | Schema output incompatible                |
| **MINOR** | Novo campo opcional, instruções ampliadas |
| **PATCH** | Wording, typos, exemplos few-shot         |

**Lifecycle:**

```mermaid
stateDiagram-v2
    [*] --> DRAFT: author
    DRAFT --> EVAL: offline eval
    EVAL --> CANDIDATE: quality gate pass
    CANDIDATE --> ACTIVE: promote prod
    ACTIVE --> DEPRECATED: superseded
    DEPRECATED --> RETIRED: remove
    CANDIDATE --> DRAFT: fail eval
```

**Rollback:** pin `prompt_version` em config — instantâneo sem deploy de código.

---

### 3.4 Memory — visão em camadas

| Camada           | Componente                 | TTL              | Storage             | Conteúdo                       |
| ---------------- | -------------------------- | ---------------- | ------------------- | ------------------------------ |
| **Working**      | Context Builder buffer     | Request          | In-memory           | Snapshot UC actual             |
| **Conversation** | Conversation Memory        | Sessão / thread  | Redis               | Multi-turn dentro de tarefa IA |
| **Project**      | Long Term Memory (project) | Vida do projecto | PG + Vector + Graph | Facts canónicos via KM/PB      |
| **Office**       | Long Term Memory (firm)    | Permanente       | KR + Vector         | Lessons, genome, manuals       |

**Regra:** LLM nunca é source of truth — memory layers **recuperam** facts já commitados no domínio.

---

### 3.5 Conversation Memory

| Atributo   | Valor                                                              |
| ---------- | ------------------------------------------------------------------ |
| **Pacote** | `src/ai_gateway/memory/conversation/`                              |
| **Scope**  | `thread_id` = hash(project_id + task_type + session_id)            |
| **Uso**    | Decomposição iterativa intent; refinamento crítica; chat assistido |

**Modelo de dados:**

```python
# conceptual
ConversationThread:
    thread_id: str
    project_id: ProjectId
    task_type: AITaskType
    turns: list[ConversationTurn]  # role, content, token_count, timestamp
    max_turns: int = 20
    max_tokens: int = 32_000
```

**Políticas:**

- Sliding window — últimos N turns + summary compressão automática
- PII scrub antes de persistir
- Expiração 24h default (configurável por studio)
- **Não** inclui decisões canónicas — apenas diálogo de assistência

---

### 3.6 Long Term Memory (facade)

| Atributo   | Valor                                                                  |
| ---------- | ---------------------------------------------------------------------- |
| **Pacote** | `src/ai_gateway/memory/long_term/`                                     |
| **Papel**  | Facade unificada sobre domínio + infra — **não duplica** Project Brain |

**Fontes canónicas (read-only ACL):**

| Fonte                  | Tipo memória      | Adapter                   |
| ---------------------- | ----------------- | ------------------------- |
| Project Brain snapshot | Structured facts  | `ProjectBrainReadACL`     |
| Knowledge Model        | Items + relations | `KnowledgeQuery` port     |
| Knowledge Repository   | Firm memory       | `KnowledgeRepositoryPort` |
| Genome principles      | Office DNA        | `GenomeQueryPort`         |
| Event store            | Audit trail       | `EventReadModel` (futuro) |

---

### 3.7 Embeddings

| Atributo          | Valor                                              |
| ----------------- | -------------------------------------------------- |
| **Pacote**        | `src/ai_gateway/embeddings/`                       |
| **API**           | `EmbeddingService.embed(texts, model?) -> vectors` |
| **Default model** | `text-embedding-3-large` (OpenAI)                  |
| **Fallback**      | `text-embedding-3-small`                           |

**Pipeline:**

1. Chunking (semantic, max 512 tokens overlap 64)
2. Cache por `sha256(normalized_text + model_id)`
3. Batch API para ingestão documental
4. Store vectors em infra KM (PgVector / Pinecone — adapter)

**Dimensões:** 3072 (large) / 1536 (small) — normalização L2 para cosine search.

---

### 3.8 RAG (Retrieval-Augmented Generation)

| Atributo          | Valor                                                   |
| ----------------- | ------------------------------------------------------- |
| **Pacote**        | `src/ai_gateway/retrieval/rag/`                         |
| **Trigger tasks** | KNOWLEDGE_EXTRACTION, CRITIQUE_EVIDENCE, INTENT_CONTEXT |

**Pipeline RAG:**

```mermaid
flowchart LR
    Q[Query from Context Builder] --> EMB[Embed query]
    EMB --> VS[Vector search scoped by project_id]
    VS --> RR[Rerank top-K]
    RR --> FIL[Filter confidence + ACL]
    FIL --> PACK[Pack into context budget]
    PACK --> PM[Prompt Manager render]
```

| Parâmetro    | Default         | Notas                       |
| ------------ | --------------- | --------------------------- |
| top_k        | 20              | Pre-rerank                  |
| rerank_k     | 8               | Cross-encoder ou LLM rerank |
| min_score    | 0.72            | Below → exclude             |
| cite_sources | **obrigatório** | `source_ref` em cada chunk  |

**Hybrid retrieval:** RAG (semântico) + Knowledge Graph (structural) fundidos no Context Builder.

---

### 3.9 Knowledge Graph (cliente infra)

| Atributo    | Valor                                                |
| ----------- | ---------------------------------------------------- |
| **Pacote**  | `src/ai_gateway/retrieval/graph/`                    |
| **Domínio** | Knowledge Model define **semântica** — graph é infra |
| **Backend** | Neo4j / PostgreSQL ltree (adapter)                   |

**Queries típicas:**

- `constraints_derived_from(document_id)`
- `items_related_to(intent_id, depth=2)`
- `conflicts_with(constraint_id)`

**Output para LLM:** subgrafo serializado (nodes + edges tipadas) — nunca Cypher/SQL exposto ao modelo em produção.

---

### 3.10 Context Builder

| Atributo   | Valor                                                          |
| ---------- | -------------------------------------------------------------- |
| **Pacote** | `src/ai_gateway/context/`                                      |
| **Papel**  | **Componente central** — monta prompt context dentro do budget |

**Input sources (prioridade):**

| Prioridade | Source                       | Max tokens % |
| ---------- | ---------------------------- | ------------ |
| P0         | System prompt (fixed)        | 15%          |
| P1         | Task instruction + schema    | 10%          |
| P2         | Workflow stage + gates       | 5%           |
| P3         | Project Brain snapshot (ACL) | 25%          |
| P4         | RAG chunks (cited)           | 30%          |
| P5         | Knowledge Graph slice        | 10%          |
| P6         | Conversation Memory turns    | 5%           |

**API:**

```python
ContextBundle = ContextBuilder.build(
    task=AITask,
    project_id=ProjectId,
    thread_id=str | None,
    token_budget=128_000,  # model-dependent
) -> ContextBundle  # sections + metadata + citations
```

**Sanitização:** strip HTML, redact secrets, truncate com priority drop (P6 first).

---

### 3.11 Model Router

| Atributo   | Valor                                                    |
| ---------- | -------------------------------------------------------- |
| **Pacote** | `src/ai_gateway/routing/model_router.py`                 |
| **Input**  | `AITaskType`, `quality_tier`, `latency_sla`, `cost_tier` |
| **Output** | `RoutingDecision(provider, model, params)`               |

**Task profiles (default v1.4):**

| Task                           | Primary                  | Tier        | Razão              |
| ------------------------------ | ------------------------ | ----------- | ------------------ |
| KNOWLEDGE_EXTRACTION           | `gpt-4o-mini`            | cost        | Alto volume chunks |
| KNOWLEDGE_EXTRACTION (complex) | `gpt-4o`                 | quality     | Brandbooks densos  |
| INTENT_DECOMPOSITION           | `gpt-4o`                 | quality     | Raciocínio         |
| DESIGN_LANGUAGE_INTERPRET      | `gpt-4o`                 | quality     | Nuance cultural    |
| CRITIQUE_SCORING               | `gpt-4o`                 | quality     | Multi-dimensional  |
| CRITIQUE_EVIDENCE              | `gpt-4o-mini`            | cost        | Retrieval assist   |
| GENOME_EXTRACTION              | `gpt-4o-mini`            | cost        | Batch pós-projecto |
| EMBEDDINGS                     | `text-embedding-3-large` | quality     | Retrieval          |
| VISION (render critique)       | `gpt-4o`                 | quality     | Multimodal         |
| VIDEO storyboard (futuro)      | Kling via adapter        | specialized | Geração vídeo      |

**Routing rules:**

1. Respect `StudioId` policy override
2. Respect budget cap → downgrade tier
3. Respect data residency → provider region filter
4. Log every routing decision (telemetry)

---

### 3.12 Fallback Router

| Atributo    | Valor                                                         |
| ----------- | ------------------------------------------------------------- |
| **Pacote**  | `src/ai_gateway/routing/fallback_router.py`                   |
| **Trigger** | HTTP 429/5xx, timeout, content filter, schema validation fail |

**Cadeia default (LLM completion):**

```
OpenAI gpt-4o
  → OpenAI gpt-4o-mini (same task, degraded)
  → Anthropic claude-sonnet (cross-provider)
  → OpenRouter auto (aggregator fallback)
  → FAIL with structured AIUnavailableError
```

**Cadeia embeddings:**

```
text-embedding-3-large
  → text-embedding-3-small
  → Google text-embedding-004
  → cached-only mode (RAG degraded)
```

**Regras:**

- Max 3 hops por request
- Exponential backoff 1s → 2s → 4s
- **Nunca** fallback para modelo que não suporta `output_schema` required
- Circuit breaker por provider (5 fails / 60s → open 30s)

---

### 3.13 Prompt Optimizer (offline)

| Atributo   | Valor                                           |
| ---------- | ----------------------------------------------- |
| **Pacote** | `src/ai_gateway/optimization/prompt_optimizer/` |
| **Modo**   | **Offline** — CI/nightly — não runtime crítico  |

**Loop:**

1. Golden dataset por task (eval fixtures)
2. A/B prompt versions
3. Métricas: schema compliance, citation accuracy, human preference proxy
4. Promote CANDIDATE → ACTIVE via PR + human approval

**Métricas:**

| Métrica                       | Target                         |
| ----------------------------- | ------------------------------ |
| JSON schema valid rate        | ≥ 99%                          |
| Citation grounding            | ≥ 95% chunks com source válida |
| Hallucination rate (eval set) | ≤ 3%                           |
| Token efficiency              | -10% vs baseline               |

---

### 3.14 Cost Optimizer

| Atributo   | Valor                                         |
| ---------- | --------------------------------------------- |
| **Pacote** | `src/ai_gateway/optimization/cost_optimizer/` |
| **Modo**   | Runtime + batch scheduling                    |

**Estratégias:**

| Estratégia                          | Economia estimada |
| ----------------------------------- | ----------------- |
| Embedding cache (content hash)      | 40–70% ingestão   |
| Prompt compression / summarization  | 15–30%            |
| Model downgrade quando budget > 80% | 20–50%            |
| Batch API for ingestion (off-peak)  | 50% vs realtime   |
| Chunk deduplication cross-docs      | 10–25%            |
| Conversation turn summarization     | 20% multi-turn    |

**Budget enforcement:**

```yaml
studio_budget:
    studio_id: studio_acme
    daily_usd_cap: 150.00
    project_soft_cap: 25.00
    on_exceed: downgrade_then_queue # not hard block by default
```

**Chargeback dimensions:** `studio_id`, `project_id`, `task_type`, `provider`, `model`.

---

### 3.15 Observability & Telemetry

| Atributo   | Valor                                         |
| ---------- | --------------------------------------------- |
| **Pacote** | `src/ai_gateway/telemetry/`                   |
| **Stack**  | OpenTelemetry + structured logs + cost ledger |

**Spans (OTel):**

```
ai.request
  ├── context.build
  ├── retrieval.rag
  ├── retrieval.graph
  ├── prompt.render
  ├── router.select
  ├── provider.call
  └── output.validate
```

**Métricas obrigatórias:**

| Métrica                     | Tipo      |
| --------------------------- | --------- |
| `ai.tokens.input`           | counter   |
| `ai.tokens.output`          | counter   |
| `ai.cost.usd`               | counter   |
| `ai.latency.ms`             | histogram |
| `ai.fallback.count`         | counter   |
| `ai.schema.validation.fail` | counter   |
| `ai.confidence.score`       | histogram |
| `ai.cache.hit`              | counter   |

**Dashboards:** por studio, project, task, provider — P95 latency, cost/day, error rate, quality proxy.

**Alerting:** budget 80/100%, circuit open, DLQ AI tasks, schema fail spike.

---

## 4. Provider Layer

**Pacote:** `src/ai_gateway/providers/`

### 4.1 Contrato unificado

```python
class LLMProvider(Protocol):
    async def complete(self, request: CompletionRequest) -> CompletionResponse: ...
    async def complete_structured(self, request: StructuredRequest) -> StructuredResponse: ...
    def supports(self, capability: ModelCapability) -> bool: ...

class EmbeddingProvider(Protocol):
    async def embed(self, texts: list[str], model: str) -> list[Vector]: ...
```

### 4.2 Providers

| Provider             | Pacote                   | Status  | Capabilities                                      |
| -------------------- | ------------------------ | ------- | ------------------------------------------------- |
| **OpenAI**           | `providers/openai/`      | P0 v1.4 | LLM, embeddings, vision, structured output        |
| **Anthropic**        | `providers/anthropic/`   | P1 v1.5 | LLM, long context, fallback                       |
| **Google**           | `providers/google/`      | P2 v1.5 | Gemini LLM, embeddings, multimodal                |
| **OpenRouter**       | `providers/openrouter/`  | P1 v1.4 | Multi-model aggregator, fallback                  |
| **Kling**            | `providers/kling/`       | P3 v2.x | Video generation / storyboard (LUMEN pipeline)    |
| **Nano Banana**      | `providers/nano_banana/` | P3 eval | Experimental / cost-disruptive models via adapter |
| **Future Providers** | `providers/registry.py`  | —       | Plugin registration                               |

**Nano Banana / Kling:** adapters isolados — capability-specific, não passam pelo path genérico de extração/conhecimento até validação de qualidade.

### 4.3 Provider registry

```python
ProviderRegistry.register("openai", OpenAIProvider)
ProviderRegistry.register("anthropic", AnthropicProvider)
# Dynamic load via entry points (future)
```

**Secrets:** env vars / vault — `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, etc. — nunca em domínio ou prompts git.

---

## 5. Como os modelos cooperam

### 5.1 Padrão multi-modelo por pipeline

Nenhum task monolítico usa um único modelo para tudo. **Cooperação especializada:**

```mermaid
sequenceDiagram
    participant UC as Use Case (KM)
    participant CB as Context Builder
    participant EMB as Embedding Model
    participant RAG as Vector Store
    participant RR as Reranker (mini LLM)
    participant LLM as Primary LLM (4o)
    participant VAL as Schema Validator

    UC->>CB: build context
    CB->>EMB: embed query
    EMB->>RAG: similarity search
    RAG->>RR: top-20 chunks
    RR->>CB: top-8 cited chunks
    CB->>LLM: structured extraction prompt
    LLM->>VAL: JSON output
    VAL->>UC: AIResult + confidence + sources
```

### 5.2 Matriz de cooperação por engine

| Engine          | Modelos envolvidos                             | Papel                               |
| --------------- | ---------------------------------------------- | ----------------------------------- |
| Knowledge Model | embedding + mini + 4o                          | Retrieve → extract structured items |
| Intent Engine   | 4o + conversation memory                       | Decompose goals with human context  |
| Design Language | 4o                                             | Interpret style dimensions          |
| Design Critic   | mini (evidence) + 4o (score) + vision optional | Evidence gather → evaluate          |
| Genome          | mini batch                                     | Propose principles post-project     |
| LUMEN (futuro)  | Kling + 4o (narrative)                         | Visual + story coherence            |

### 5.3 Regra de ouro

> **Modelos propõem; domínio dispõe; humanos decidem.**

LLMs nunca escrevem directamente em `Decision`, `Intent` (declare), ou `GenomePrinciple` (approve) — adapters mapeiam `AIResult` → commands que passam por guards.

---

## 6. Como o contexto é criado

### 6.1 Pipeline Context Builder (10 passos)

1. **Resolve task** — `AITaskType` + prompt version
2. **Load ACL snapshot** — Project Brain read-only DTO (no entities)
3. **Scope retrieval** — filter by `project_id`, workflow stage
4. **RAG retrieve** — vector search + rerank
5. **Graph expand** — 1-hop relations from top items
6. **Load conversation** — thread turns if multi-turn
7. **Load firm memory** — optional KR/genome refs (studio policy)
8. **Budget pack** — priority truncation P6→P4
9. **Render prompt** — Prompt Manager
10. **Emit ContextBundle** — hash for cache + audit

### 6.2 Context preservation keys

| Key                | Propósito                  |
| ------------------ | -------------------------- |
| `context_hash`     | Cache semântico same-input |
| `correlation_id`   | Trace cross-service        |
| `citation_map`     | chunk_id → source_ref      |
| `snapshot_version` | PB read model version      |
| `thread_id`        | Conversation continuity    |

---

## 7. Como decisões são tomadas

A plataforma IA **não toma decisões de negócio**. Toma **decisões operacionais**:

| Decisão                  | Quem decide      | Critério                         |
| ------------------------ | ---------------- | -------------------------------- |
| Qual modelo usar         | Model Router     | task profile + budget + SLA      |
| Fallback                 | Fallback Router  | error class + circuit state      |
| Incluir chunk RAG        | Context Builder  | score ≥ threshold + ACL          |
| Aceitar output LLM       | Schema Validator | JSON schema + confidence         |
| Promover knowledge       | **Humano**       | confidence ≥ threshold OR review |
| Declarar intent          | **Humano**       | AuthorshipGuard                  |
| Registrar decision       | **Humano**       | Immutable append                 |
| Aprovar genome principle | **Humano**       | Review pipeline                  |

**Fluxo decisão humana assistida:**

```
AI suggestion (confidence 0.82)
  → UI / API presents with sources
  → Human confirms | edits | rejects
  → Domain command (only on confirm)
  → Domain event (fact)
```

---

## 8. Como ocorre failover

```mermaid
flowchart TD
    REQ[AI Request] --> MR[Model Router primary]
    MR --> CALL[Provider call]
    CALL --> OK{Success?}
    OK -->|Yes| VAL[Validate schema]
    OK -->|429/5xx/timeout| FR[Fallback Router]
    FR --> CB{Circuit open?}
    CB -->|No| NEXT[Next provider/model]
    CB -->|Yes| SKIP[Skip provider]
    NEXT --> CALL
    VAL --> PASS{Valid?}
    PASS -->|Yes| RET[Return AIResult]
    PASS -->|No| RETRY{Retries left?}
    RETRY -->|Yes| FR
    RETRY -->|No| DLQ[AI Task DLQ + alert]
    SKIP --> FR
```

**Degraded modes:**

| Modo                  | Comportamento                                |
| --------------------- | -------------------------------------------- |
| **Cache-only RAG**    | Embeddings indisponíveis — usar último index |
| **Rule-based critic** | LLM down — checklist dimensions only         |
| **Queue async**       | Realtime fail — ingest job queued            |
| **Hard fail**         | Auth/decision paths — never silent degrade   |

---

## 9. Como reduzir custo

| #   | Tactica                                 | Componente                  |
| --- | --------------------------------------- | --------------------------- |
| 1   | Cache embeddings por hash               | Embeddings + Cost Optimizer |
| 2   | `gpt-4o-mini` default para volume       | Model Router                |
| 3   | Batch ingestão off-peak                 | Cost Optimizer scheduler    |
| 4   | Token budget no Context Builder         | Context Builder             |
| 5   | Summarize conversation turns            | Conversation Memory         |
| 6   | Dedup chunks cross-document             | RAG pipeline                |
| 7   | Studio/project daily caps               | Cost Optimizer              |
| 8   | Prompt compression (P6 drop first)      | Context Builder             |
| 9   | OpenRouter price routing (non-critical) | Fallback Router             |
| 10  | Eval-driven prompt shortening           | Prompt Optimizer            |

**ROI tracking:** `cost_per_successful_extraction`, `cost_per_confirmed_intent_goal`.

---

## 10. Como aumentar qualidade

| #   | Tactica                                | Componente                 |
| --- | -------------------------------------- | -------------------------- |
| 1   | Structured output + JSON schema        | Prompt Manager + Validator |
| 2   | Mandatory citations in RAG             | RAG + Context Builder      |
| 3   | Hybrid RAG + Knowledge Graph           | Retrieval layer            |
| 4   | Reranking top-K                        | RAG pipeline               |
| 5   | Golden eval sets + Prompt Optimizer    | Offline CI                 |
| 6   | Human-in-the-loop below threshold      | Domain KM/IE rules         |
| 7   | Task-specific model (4o for reasoning) | Model Router quality tier  |
| 8   | Vision for render critique             | Provider Layer             |
| 9   | Confidence calibration per task        | Telemetry feedback loop    |
| 10  | Few-shot examples versioned in prompts | Prompt Versioning          |

**Quality gates before ACTIVE prompt:**

- Schema valid ≥ 99%
- Grounding ≥ 95%
- No regression vs baseline on golden set

---

## 11. Como preservar contexto

| Horizonte      | Mecanismo                                   | Preservação                             |
| -------------- | ------------------------------------------- | --------------------------------------- |
| **Request**    | ContextBundle hash + correlation_id         | Reprodutibilidade audit                 |
| **Conversa**   | Conversation Memory (Redis) + summarization | Multi-turn sem perda semântica          |
| **Projecto**   | Project Brain + Knowledge Model (canónico)  | Verdade durável — **não** só LLM window |
| **Escritório** | Knowledge Repository + Genome               | Compounding cross-project               |
| **Audit**      | Event store + AI telemetry ledger           | Traceability Constitution §3            |
| **Retrieval**  | Embeddings + graph persistidos              | RAG re-hidrata contexto antigo          |

**Anti-patterns proibidos:**

- Confiar na janela de contexto LLM como memória do projecto
- Persistir decisões apenas em chat history
- Omitir `source_references` em extracções

**Pattern correcto:**

```
Long-term truth → Domain aggregates
Retrieval → Context Builder rehydrates per task
Conversation → ephemeral assist thread only
```

---

## 12. Estrutura de pacotes (target)

```
src/ai_gateway/
├── __init__.py
├── gateway.py                 # AIGateway facade
├── tasks/                     # AITaskType, AIResult, errors
├── context/
│   ├── builder.py
│   ├── budget.py
│   └── sanitizer.py
├── prompts/
│   ├── registry.py
│   ├── renderer.py
│   └── knowledge/…/v1.0.0.yaml
├── memory/
│   ├── conversation/
│   └── long_term/
├── retrieval/
│   ├── rag/
│   └── graph/
├── embeddings/
│   └── service.py
├── routing/
│   ├── model_router.py
│   └── fallback_router.py
├── optimization/
│   ├── prompt_optimizer/
│   └── cost_optimizer/
├── providers/
│   ├── base.py
│   ├── openai/
│   ├── anthropic/
│   ├── google/
│   ├── openrouter/
│   ├── kling/
│   ├── nano_banana/
│   └── registry.py
├── telemetry/
│   ├── metrics.py
│   └── tracing.py
└── middleware/
    ├── rate_limit.py
    └── auth.py
```

---

## 13. Integração com bounded contexts

| Domain Port                 | AI Gateway path                    | Task Type                   |
| --------------------------- | ---------------------------------- | --------------------------- |
| `KnowledgeIndexer`          | context → RAG → extract            | `KNOWLEDGE_EXTRACTION`      |
| `IntentDecomposer`          | context → conversation → decompose | `INTENT_DECOMPOSITION`      |
| `DesignLanguageInterpreter` | context → interpret                | `DESIGN_LANGUAGE_INTERPRET` |
| `CritiqueEvaluator`         | context → RAG evidence → score     | `CRITIQUE_SCORING`          |
| Genome extractor            | context → propose                  | `GENOME_EXTRACTION`         |

**Fluxo:**

```
Use Case → Domain Port (interface)
         → Infra Adapter (atlas/.../infrastructure/ai/)
         → AIGateway.execute()
         → AIResult → ACL → Domain command suggestion
```

---

## 14. Roadmap de implementação

| Release  | Entregáveis AI Platform                                                                                         |
| -------- | --------------------------------------------------------------------------------------------------------------- |
| **v1.4** | OpenAI provider, Prompt Manager v1, Embeddings, RAG basic, Model Router, Context Builder v1, Telemetry baseline |
| **v1.5** | Anthropic + OpenRouter fallback, Cost Optimizer budgets, Conversation Memory, Prompt Optimizer CI               |
| **v1.5** | Knowledge Graph client, hybrid retrieval, quality dashboards                                                    |
| **v2.0** | Google provider, batch pipeline, event-sourced AI audit, Kling adapter (LUMEN)                                  |
| **v2.x** | Nano Banana eval, multi-region, custom studio model policies                                                    |

**Pré-requisito:** ADR-0030 (AI Platform Architecture) — recomendado antes de código v1.4.

---

## 15. Diagrama — plataforma completa

```mermaid
flowchart TB
    subgraph domain [Domain Layer — zero AI]
        PB[Project Brain]
        KM[Knowledge Model]
        IE[Intent Engine]
        DC[Design Critic]
    end

    subgraph infra_adapters [Infrastructure AI Adapters]
        A1[OpenAIKnowledgeIndexer]
        A2[OpenAIIntentDecomposer]
        A3[OpenAICritiqueEvaluator]
    end

    subgraph ai_platform [AI Platform]
        GW[AI Gateway]
        PM[Prompt Manager]
        CB[Context Builder]
        MR[Model Router]
        FR[Fallback Router]
        CM[Conversation Memory]
        LTM[Long Term Memory]
        RAG[RAG]
        KG[Knowledge Graph]
        EMB[Embeddings]
        CO[Cost Optimizer]
        TEL[Telemetry]
    end

    subgraph providers [Providers]
        OAI[OpenAI]
        ANT[Anthropic]
        GOO[Google]
        ORT[OpenRouter]
        KLI[Kling]
        NNB[Nano Banana]
    end

    PB & KM & IE & DC --> infra_adapters
    infra_adapters --> GW
    GW --> PM & CB & MR & CO & TEL
    CB --> RAG & KG & CM & LTM & EMB
    MR --> FR --> OAI & ANT & GOO & ORT & KLI & NNB
    LTM -.->|read ACL| PB & KM
```

---

## 16. Non-goals e compliance

| Item             | Política                               |
| ---------------- | -------------------------------------- |
| Autoria          | IA nunca `author_id`                   |
| Decisões         | IA nunca escreve `Decision`            |
| Geometria        | IA nunca mesh/canonical geometry       |
| PII              | Scrub antes de provider call           |
| Data residency   | EU/US routing policy per studio        |
| Prompt injection | Input sanitization + output validation |
| Retention        | Conversation 24h default; audit 7y     |

---

## 17. Referências

| Documento                                                     | Conteúdo                |
| ------------------------------------------------------------- | ----------------------- |
| [ADR-0014](../adr/0014-ai-gateway-isolation.md)               | Isolamento              |
| [ENGINES_CATALOG §13](ENGINES_CATALOG.md)                     | AI Gateway engine ficha |
| [DOMAIN_EVENTS_CATALOG](DOMAIN_EVENTS_CATALOG.md)             | Eventos pós-AI (domain) |
| [BC_INTEGRATION_MATRIX INT-070–073](BC_INTEGRATION_MATRIX.md) | Fronteira técnica       |

---

## Histórico do Documento

| Versão | Data       | Alterações                                                  |
| ------ | ---------- | ----------------------------------------------------------- |
| 1.0    | 2026-07-23 | Arquitectura completa AI Platform — Enterprise Architecture |
