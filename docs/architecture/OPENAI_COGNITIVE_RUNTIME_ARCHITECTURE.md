# OpenAI Cognitive Runtime Architecture

## AUT-14 — Autoridade Máxima sobre o Runtime Cognitivo OpenAI

| Field                        | Value                                                                                                                                                                                                                                                                                                                                                                         |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**              | AUT14-PEAI-2026                                                                                                                                                                                                                                                                                                                                                               |
| **Version**                  | 1.0                                                                                                                                                                                                                                                                                                                                                                           |
| **Status**                   | **Active — Maximum OpenAI Cognitive Runtime Authority**                                                                                                                                                                                                                                                                                                                       |
| **Owner**                    | Chief AI Architect · Chief Systems Architect                                                                                                                                                                                                                                                                                                                                  |
| **Co-owners**                | Platform Engineering Lead · Security Lead                                                                                                                                                                                                                                                                                                                                     |
| **Issued under**             | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #127                                                                                                                                                                                                                                                                                                    |
| **Parent authority**         | [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) · [Reasoning Architecture](REASONING_ARCHITECTURE.md) · [Constitution](../00_Constitution.md)                                                                                                                                                                                                                             |
| **Execution alignment**      | [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md) AUT01 · [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md) DEV24                                                                                                                                                                                                        |
| **Implementation alignment** | [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10 · [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP03 · [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP11 |
| **Platform alignment**       | [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md) · [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md) ENG05                                                                                                                                                                                                                                       |
| **Sibling alignment**        | [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT02 · [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md) AUT03                                                                                                                                                                                         |
| **Last Reviewed**            | 2026-07-23                                                                                                                                                                                                                                                                                                                                                                    |
| **Horizon**                  | Permanent — evolves via EDR + ADR + versioned amendment                                                                                                                                                                                                                                                                                                                       |
| **Nature**                   | **OpenAI cognitive runtime** — Responses API integration — not execution · not platform control                                                                                                                                                                                                                                                                               |

**Autoridade:** Este documento estabelece **oficialmente** a OpenAI Cognitive Runtime Architecture do PE AI Studio.

Define **como a plataforma utiliza a OpenAI Responses API como motor cognitivo** — prompt assembly · structured outputs · tool calling · streaming · memory · context · cost · recovery · security.

**IMPORTANTE:** O GPT **NÃO controla directamente** Rhino · Grasshopper · Revit · AutoCAD · 3ds Max · QGIS. O GPT **produz raciocínio**. O PE AI Studio **executa** — via AUT01 · IMP10 · DEV06 · DEV16.

**Nenhum subsistema invocará OpenAI fora da autoridade definida neste documento.**

---

## Distinção inviolável

| Documento                                                                      | Pergunta                                                   | Escopo                                       |
| ------------------------------------------------------------------------------ | ---------------------------------------------------------- | -------------------------------------------- |
| **OpenAI Cognitive Runtime (este doc)**                                        | _Como integrar OpenAI Responses API como motor cognitivo?_ | API · prompts · tools · cache · cost — AUT14 |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                            | _Como raciocinar de forma justificável?_                   | Hypotheses · evidence · confidence — RA      |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)      | _Como executar trabalho autonomamente?_                    | AEC · platforms — AUT01                      |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md) | _Como invocar ferramentas com segurança?_                  | Registry · authorize — DEV24 · IMP10         |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                     | _Como organizar providers multi-vendor?_                   | Provider layer — broader                     |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)  | _Como operar Rhino?_                                       | AUT-RH — AUT02                               |
| GPT → RhinoCommon direct                                                       | _Controlo directo CAD?_                                    | **Forbidden** — AUT14R1                      |

**Regra de fronteira:** OpenAI Runtime **propõe** raciocínio · decisões estruturadas · tool _requests_. PE AI Studio **valida** · **autoriza** · **executa** via stack oficial. LLM **nunca** é autoridade de raciocínio — RA · ReR1–7.

---

## Princípio Fundamental

```
GPT  →  Reasoning · Structured Decision · Tool Request
          ↓
PE AI Studio  →  Validate · Authorize · Execute (AUT01 · IMP10 · DEV06/16)
          ↓
Platform  →  Rhino · GH · Revit · …
```

O modelo **pensa**. A plataforma **actua**. A separação é **inviolável**.

> _"O OpenAI Cognitive Runtime transforma inferência de modelo em propostas rastreáveis — nunca em acções directas sobre software profissional."_

---

## 1. Architecture Overview

### 1.1 Runtime identity

| Field                | Value                                                                          |
| -------------------- | ------------------------------------------------------------------------------ |
| **Runtime ID**       | `OCR` — OpenAI Cognitive Runtime                                               |
| **Graph schema**     | `OCR_*`                                                                        |
| **Primary API**      | OpenAI **Responses API**                                                       |
| **Adapter location** | `infrastructure/adapters/llm/openai/` — ENG05                                  |
| **Forbidden zones**  | `domain/` · `application/` · `apps/rhino-plugin/` · DEV04 · DEV08 — OpenAI SDK |

### 1.2 Component stack

| Component                       | Responsibility                       |
| ------------------------------- | ------------------------------------ |
| **Responses Client**            | HTTP · auth · retry · rate limit     |
| **Prompt Assembler**            | System · task · context · tools      |
| **Context Builder**             | Memory · KG · session · briefing     |
| **Structured Output Validator** | JSON schema · RA alignment           |
| **Tool Call Router**            | Parse → DEV24 · IMP10 — never direct |
| **Stream Handler**              | SSE · partial · cancel               |
| **Token Budget Manager**        | Count · truncate · prioritize        |
| **Cost Controller**             | Budget · metering · alerts           |
| **Cache Layer**                 | Local + semantic                     |
| **Observability Emitter**       | Trace · metrics · audit              |
| **Recovery Manager**            | Retry · fallback · degrade           |

### 1.3 Official graph

```mermaid
flowchart TB
    subgraph Input
        TASK[Cognitive Task]
        CTX[Context Sources]
    end

    subgraph AUT14["OpenAI Cognitive Runtime"]
        PA[Prompt Assembler]
        TB[Token Budget]
        RC[Responses Client]
        SH[Stream Handler]
        SO[Structured Output Validator]
        TCR[Tool Call Router]
        CC[Cost Controller]
        CACHE[Cache Layer]
    end

    subgraph PE["PE AI Studio Execution"]
        RA[Reasoning Architecture]
        AUT01[Autonomous Execution]
        IMP10[Tool Invocation IMP10]
        PLAT[Rhino · GH · BIM]
    end

    TASK --> PA
    CTX --> PA
    PA --> TB --> RC
    RC --> SH
    RC --> SO
    RC --> TCR
    CACHE --> RC
    CC --> RC
    SO --> RA
    TCR --> IMP10 --> AUT01 --> PLAT
```

---

## 2. Responses API

### 2.1 API surface

| Operation                | Use                                            |
| ------------------------ | ---------------------------------------------- |
| **`responses.create`**   | Primary completion · tools · structured output |
| **`responses.retrieve`** | Poll async · recovery                          |
| **`responses.cancel`**   | User cancel · timeout                          |
| **`responses.stream`**   | Streaming — §5                                 |

### 2.2 Request contract

```yaml
ocr_request:
    id: OCR-REQ-{uuid}
    model: gpt-4o | gpt-4o-mini | o-series-reasoning
    input: assembled_prompt_ref
    tools: [tool_schema_refs] # PE AI Studio registry only
    response_format: json_schema | text
    max_output_tokens: budget_derived
    temperature: task_policy
    store: false # default — privacy
    metadata:
        correlation_id: COR-{uuid}
        session_id: SES-{uuid}
        project_id: PRJ-{uuid}
        task_type: intent | briefing | planning | critique | ...
```

### 2.3 Model selection policy

| Task class                | Default model            | Rationale                     |
| ------------------------- | ------------------------ | ----------------------------- |
| **Structured extraction** | `gpt-4o-mini`            | Cost · schema adherence       |
| **Complex reasoning**     | `gpt-4o` / o-series      | Depth · trade-offs            |
| **Vision / drawing**      | `gpt-4o` vision          | Multimodal                    |
| **Embeddings**            | `text-embedding-3-large` | Separate path — not Responses |
| **Fallback**              | `gpt-4o-mini`            | §11                           |

**AUT14R2:** Model selection **must** be policy-driven — never hardcoded in domain.

---

## 3. Prompt Assembly

### 3.1 Assembly pipeline

```
Load prompt template (versioned)
    → Inject system constitution + AUT14 rules summary
    → Inject task instruction
    → Inject assembled context (§7)
    → Inject tool definitions (DEV24 registry subset)
    → Inject output schema (§4)
    → Token budget trim (§8)
    → Seal prompt hash for cache + audit
```

### 3.2 Prompt layers

| Layer                      | Priority   | Content                          |
| -------------------------- | ---------- | -------------------------------- |
| **P0 — Constitution**      | Never drop | Human authorship · no direct CAD |
| **P1 — Task**              | Never drop | Task type · objective            |
| **P2 — Output schema**     | Never drop | Structured output spec           |
| **P3 — Tool defs**         | High       | Authorized tools only            |
| **P4 — Reasoning context** | Medium     | RA trace · hypotheses            |
| **P5 — RAG / KG**          | Medium     | Cited chunks                     |
| **P6 — Conversation**      | Low        | Recent turns                     |
| **P7 — Examples**          | Lowest     | Few-shot — trim first            |

**AUT14R3:** Constitution layer **always** present — includes "GPT does not control platforms directly".

---

## 4. Structured Outputs

### 4.1 Schema binding

| Output type                 | Schema owner  | Validation                        |
| --------------------------- | ------------- | --------------------------------- |
| **Intent proposal**         | IMP05 · DEV02 | JSON Schema strict                |
| **Briefing extraction**     | DOC01 BIR     | DOC01 schemas                     |
| **Tool call batch**         | DEV24         | Tool arg schemas                  |
| **Reasoning step**          | RA            | REA_* graph fragment              |
| **Decision recommendation** | RA            | Recommendation ≠ Decision — ReR10 |
| **Plan slice**              | DEV21         | Planning graph partial            |

### 4.2 Validation pipeline

```
Raw model output
    → Parse JSON
    → Schema validate (strict)
    → Semantic validate (RA rules)
    → Confidence attach (L0–L5)
    → Provenance attach (model · prompt hash)
    → Emit OCR Structured Result
```

**AUT14R4:** Unvalidated structured output **forbidden** downstream — block + retry or fallback.

**AUT14R5:** `Decision` type outputs **require** hypothesis + evidence refs — ReR1 · ReR2.

---

## 5. Streaming

| Concern                  | Policy                                              |
| ------------------------ | --------------------------------------------------- |
| **Transport**            | SSE via Responses stream API                        |
| **Partial JSON**         | Buffer until schema-complete or timeout             |
| **UI relay**             | IMP12/IMP13 — human-readable tokens only            |
| **Tool calls in stream** | Buffer complete tool_call objects                   |
| **Cancel**               | Propagate to `responses.cancel` · abort IMP10 queue |
| **Backpressure**         | Pause read if consumer slow                         |

### Stream events

| Event                        | Action                 |
| ---------------------------- | ---------------------- |
| `response.output_text.delta` | UI stream (if allowed) |
| `response.output_item.done`  | Validate item          |
| `response.completed`         | Final validation       |
| `response.failed`            | Recovery — §19         |

**AUT14R6:** Streaming tool calls **must** be complete before IMP10 dispatch.

---

## 6. Memory

### 6.1 Memory integration

| Memory type      | Source                  | Injection             |
| ---------------- | ----------------------- | --------------------- |
| **Working**      | IMP03 session scope     | Current task window   |
| **Episodic**     | IMP03 · DEV05/14 events | Recent project events |
| **Semantic**     | IMP04 · KG              | RAG retrieval         |
| **Conversation** | IMP12                   | Thread turns          |
| **Briefing**     | DOC01 BIR               | Sealed handoff        |

### 6.2 Memory rules

**AUT14R7:** Memory injection **read-only** — model cannot mutate IMP03/IMP04 directly via API.

**AUT14R8:** Cross-project memory **forbidden** without explicit authorization — AUT01R14 aligned.

---

## 7. Context Assembly

### 7.1 Context builder (10-step — aligned AI Platform)

1. Resolve `task_type` + prompt version
2. Load ACL snapshot — project scope
3. Scope retrieval — filters
4. RAG retrieve — vector + rerank
5. KG 1-hop expand
6. Load conversation thread
7. Load briefing handoff (DOC01) if applicable
8. Token budget pack — priority P7→P4 trim
9. Render assembled context block
10. Emit `ContextBundle` — hash · citation_map

### 7.2 Context bundle

```yaml
context_bundle:
    hash: sha256
    correlation_id: COR-{uuid}
    citation_map: { chunk_id: source_ref }
    token_count: n
    truncated: [layer_ids]
    snapshot_version: PB-v
```

---

## 8. Token Budget

| Budget tier         | Default cap            | Scope                 |
| ------------------- | ---------------------- | --------------------- |
| **Input max**       | 128k — model dependent | Hard cap              |
| **Output max**      | 4k–16k by task         | Policy                |
| **Reserved system** | 2k                     | Constitution + schema |
| **Reserved tools**  | 8k                     | Tool defs             |
| **Context pool**    | Remainder              | RAG + memory          |

### Truncation order

P7 → P6 → P5 (partial) → P4 (partial) — **never** P0–P3.

**AUT14R9:** Token overflow **must** log truncated layers — never silent drop of P0–P3.

---

## 9. Cost Control

| Control                  | Mechanism                                  |
| ------------------------ | ------------------------------------------ |
| **Per-request estimate** | Pre-flight token count                     |
| **Per-session budget**   | IMP11 session metadata                     |
| **Per-project budget**   | Project Brain policy                       |
| **Daily org cap**        | Platform config                            |
| **Alert thresholds**     | 50% · 80% · 95%                            |
| **Hard stop**            | Block OCR at 100% — Human Review to extend |

### Cost record

```yaml
cost_record:
    request_id: OCR-REQ-{uuid}
    model: gpt-4o
    input_tokens: n
    output_tokens: n
    estimated_usd: x.xx
    session_accumulated: y.yy
    project_accumulated: z.zz
```

**AUT14R10:** Cost exceed on autonomous run → pause AUT01 cycle — AUT01R7 aligned.

---

## 10. Retries

| Failure type               | Retry policy                       |
| -------------------------- | ---------------------------------- |
| **429 rate limit**         | Exponential backoff + jitter — §12 |
| **5xx server**             | Max 3 retries                      |
| **Timeout**                | 1 retry with reduced context       |
| **Schema validation fail** | 2 retries with repair prompt       |
| **Content filter**         | No retry — Human Review            |
| **Auth error**             | No retry — alert                   |

**AUT14R11:** Max 3 API retries per OCR request — then fallback §11.

---

## 11. Fallbacks

| Trigger                               | Fallback                                |
| ------------------------------------- | --------------------------------------- |
| **Primary model unavailable**         | Secondary model — policy chain          |
| **OpenAI outage**                     | Anthropic / OpenRouter — AI Platform    |
| **Structured output persistent fail** | Degrade to text + manual parse — logged |
| **Cost cap hit**                      | `gpt-4o-mini` or block                  |
| **Context too large**                 | Aggressive truncation + warn            |

### Fallback chain (default)

```
gpt-4o → gpt-4o-mini → cached response (§13) → Human Review
```

**AUT14R12:** Fallback **must** log model switch + reason in OCR audit.

---

## 12. Rate Limits

| Layer                   | Handling                       |
| ----------------------- | ------------------------------ |
| **OpenAI RPM/TPM**      | Client-side token bucket       |
| **Org limits**          | Central quota service          |
| **Concurrent requests** | Semaphore — default 10/session |
| **Priority queue**      | Human-initiated > autonomous   |

| Header                    | Action        |
| ------------------------- | ------------- |
| `x-ratelimit-remaining-*` | Metrics       |
| `retry-after`             | Honor exactly |

**AUT14R13:** Rate limit storm **must not** cascade to platform execution — queue OCR only.

---

## 13. Caching

### 13.1 Cache tiers

| Tier                     | Key                         | TTL                            |
| ------------------------ | --------------------------- | ------------------------------ |
| **L1 — Local in-memory** | prompt_hash + context_hash  | 5 min                          |
| **L2 — Local disk**      | Same + model                | 1 h — §23                      |
| **L3 — Semantic**        | embedding similarity > 0.98 | Policy                         |
| **L4 — Response store**  | OpenAI `store:true`         | **Disabled default** — privacy |

### Cache invalidation

- Project context change
- Tool registry change
- Prompt version bump
- Memory write to session

**AUT14R14:** Cache hit **must** still emit audit record — no silent skip.

**AUT14R15:** PII-bearing responses **never** cached L2+ without redaction.

---

## 14. Observability

| Signal         | Destination                                      |
| -------------- | ------------------------------------------------ |
| **Trace span** | `ocr.responses.create` — ENG10                   |
| **Metrics**    | latency · tokens · cost · error rate             |
| **Logs**       | request_id · model · correlation_id — no secrets |
| **Audit**      | Full OCR Audit Record — §24                      |

### Key metrics

| Metric                 | Alert    |
| ---------------------- | -------- |
| `ocr_latency_p95`      | > 30s    |
| `ocr_schema_fail_rate` | > 5%     |
| `ocr_cost_daily`       | > budget |
| `ocr_fallback_rate`    | > 10%    |

---

## 15. Session Management

| Concern               | Binding                                                                     |
| --------------------- | --------------------------------------------------------------------------- |
| **OCR session**       | 1:1 with IMP11 Session                                                      |
| **Thread continuity** | IMP12 conversation_id → Responses `previous_response_id` when policy allows |
| **Correlation**       | COR-* across OCR → IMP10 → AUT01                                            |
| **Lifecycle**         | Created on cognitive task · sealed on terminal                              |
| **Timeout**           | Idle 30 min · max 4 h autonomous                                            |

**AUT14R16:** OCR session **never** spans tenants or projects without re-bind.

---

## 16. Reasoning

OpenAI Runtime **feeds** [Reasoning Architecture](REASONING_ARCHITECTURE.md) — **does not replace** it.

| OCR output                    | RA mapping                             |
| ----------------------------- | -------------------------------------- |
| Chain-of-thought (if exposed) | Reasoning Trace fragment               |
| Structured hypothesis         | Hypothesis Graph node                  |
| Evidence citations            | Evidence Chain                         |
| Confidence score              | L0–L5 — model hint only · RA validates |
| Trade-off analysis            | Trade-off Analysis artefact            |

**AUT14R17:** Model confidence **never** sole authority — RA L0–L5 · ReR6.

**AUT14R18:** Reasoning Trace **sealed** in RA before Decision register — ReR12.

---

## 17. Decision Outputs

| Output                  | Status               | Downstream                |
| ----------------------- | -------------------- | ------------------------- |
| **Recommendation**      | Advisory             | Human · RA review — ReR10 |
| **Proposed Intent**     | Requires human L5    | IMP05 — Constitution      |
| **Proposed Plan slice** | Validated → IMP07    | DEV21                     |
| **Tool call request**   | Validated → IMP10    | DEV24                     |
| **Decision**            | **Forbidden direct** | Human L5 only             |

```yaml
decision_output:
    type: recommendation | proposed_intent | tool_request
    hypothesis_id: HYP-{uuid}
    evidence_refs: [...]
    confidence_hint: L2
    requires_human_l5: true | false
    reasoning_trace_ref: REA-{uuid}
```

**AUT14R19:** OCR **never** emits sealed `Decision` — Constitution · ReR10.

---

## 18. Tool Invocation

### 18.1 Tool call flow

```mermaid
sequenceDiagram
    participant OCR as OpenAI Runtime
    participant VAL as Response Validator
    participant IMP10 as Tool Invocation
    participant DEV24 as Tool Policy
    participant AUT as AUT01/AUT02/03

    OCR->>VAL: tool_calls[]
    VAL->>DEV24: authorize each
    alt authorized
        VAL->>IMP10: dispatch
        IMP10->>AUT: execute platform op
        AUT-->>IMP10: result
        IMP10-->>OCR: tool_result (next turn)
    else denied
        VAL-->>OCR: tool_error — policy
    end
```

### 18.2 Tool rules

| Rule                   | Detail                                |
| ---------------------- | ------------------------------------- |
| **Registry only**      | Tools from DEV24 — AUT14R20           |
| **No Rhino/GH direct** | Tools are PE AI Studio abstractions   |
| **Args validation**    | JSON Schema per tool                  |
| **Result size cap**    | Truncate · summarize before re-inject |
| **Parallel tools**     | Max 5 per turn — policy               |

**AUT14R1:** GPT **never** invokes Rhino · Grasshopper · Revit · AutoCAD · 3ds Max · QGIS directly.

**AUT14R20:** Tool definitions **only** from DEV24 registry — no ad-hoc tools in prompt.

---

## 19. Response Validation

| Check               | Fail action                   |
| ------------------- | ----------------------------- |
| JSON parse          | Retry · fallback              |
| Schema strict       | Retry with repair prompt      |
| RA semantic rules   | Block · log                   |
| Citation integrity  | Warn · block if critical      |
| Tool call schema    | Reject call · continue others |
| Content policy      | Human Review                  |
| Hallucination guard | Cross-check KG when available |

**AUT14R21:** Invalid response **never** forwarded to IMP10 or AUT01 without validation pass or explicit degrade policy.

---

## 20. Recovery

| Scenario                    | Recovery                                     |
| --------------------------- | -------------------------------------------- |
| **Mid-stream disconnect**   | Retrieve partial · retry                     |
| **Partial tool batch**      | Complete authorized subset · report failures |
| **Session expire**          | Rebuild context · new OCR-REQ                |
| **Provider outage**         | Fallback §11                                 |
| **Validation loop exhaust** | Human Review + audit                         |

**AUT14R22:** Recovery **must** produce OCR Recovery Report — links to AUT01 Recovery Report when execution affected.

---

## 21. Security

| Control                      | Implementation                       |
| ---------------------------- | ------------------------------------ |
| **API key isolation**        | Vault · env — §22                    |
| **No keys in prompts/logs**  | Redaction                            |
| **Prompt injection defense** | Tool boundary · param validation     |
| **Output sanitization**      | Before UI · before storage           |
| **Tenant isolation**         | Request scoping                      |
| **Data residency**           | Policy per org — store:false default |
| **Content logging**          | Opt-in · redacted default            |
| **SOC2 alignment**           | Audit trail — §24                    |

**AUT14R23:** Production OCR **must** use `store: false` unless org policy + legal approval.

---

## 22. API Keys

| Rule         | Detail                                    |
| ------------ | ----------------------------------------- |
| **Storage**  | Secret manager · `OPENAI_API_KEY` env     |
| **Rotation** | 90-day policy · zero-downtime swap        |
| **Scope**    | Org-level · project sub-keys if available |
| **Access**   | OCR adapter only — ENG05R7                |
| **CI/CD**    | Mock adapter — no live keys in CI         |
| **Audit**    | Key id · never value                      |

**AUT14R24:** API key **never** in repository · prompts · logs · client bundles.

---

## 23. Local Cache

| Store          | Path                                | Format                            |
| -------------- | ----------------------------------- | --------------------------------- |
| **Disk cache** | `{data_dir}/ocr/cache/`             | JSON · encrypted at rest optional |
| **Index**      | LRU · max 500 MB default            |                                   |
| **Entry**      | hash · response · metadata · expiry |                                   |
| **Eviction**   | LRU + TTL                           |                                   |

Local cache **complements** — does not replace — IMP03 memory.

---

## 24. Audit — OCR Audit Record

| Field                            | Content                     |
| -------------------------------- | --------------------------- |
| `request_id`                     | OCR-REQ-*                   |
| `model`                          | Actual model used           |
| `prompt_hash`                    | Sealed                      |
| `context_hash`                   | ContextBundle               |
| `input_tokens` / `output_tokens` | Counts                      |
| `cost_usd`                       | Estimated                   |
| `cache_hit`                      | bool                        |
| `fallback_used`                  | bool + reason               |
| `structured_output_valid`        | bool                        |
| `tool_calls`                     | ids · outcomes              |
| `validation_result`              | pass/fail                   |
| `correlation_id`                 | Full chain                  |
| `retention`                      | Project policy · min 1 year |

---

## 25. Mermaid — Cognitive vs Execution Split

```mermaid
flowchart LR
    subgraph Cognitive["Cognitive Layer — AUT14"]
        GPT[OpenAI Responses API]
        REASON[Reasoning Output]
        TOOLS[Tool Requests]
    end

    subgraph Platform["Execution Layer — AUT01"]
        VAL[Validate · Authorize]
        EXEC[Task Execution]
        RH[AUT-RH Rhino]
        GH[AUT-GH Grasshopper]
    end

    GPT --> REASON
    GPT --> TOOLS
    REASON --> RA[Reasoning Architecture]
    TOOLS --> VAL --> EXEC
    EXEC --> RH & GH

    style GPT fill:#e8f4ea
    style RH fill:#fde8e8
    style GH fill:#fde8e8
```

---

## 26. Rules — AUT14R1–AUT14R25

| Rule         | Statement                                                                      |
| ------------ | ------------------------------------------------------------------------------ |
| **AUT14R1**  | GPT **never** controls Rhino · GH · Revit · AutoCAD · 3ds Max · QGIS directly. |
| **AUT14R2**  | Model selection **must** be policy-driven — not hardcoded in domain.           |
| **AUT14R3**  | Constitution prompt layer **always** present.                                  |
| **AUT14R4**  | Unvalidated structured output **forbidden** downstream.                        |
| **AUT14R5**  | Decision-type outputs **require** hypothesis + evidence refs.                  |
| **AUT14R6**  | Streaming tool calls **complete** before IMP10 dispatch.                       |
| **AUT14R7**  | Memory injection **read-only** for model.                                      |
| **AUT14R8**  | Cross-project memory **forbidden** without authorization.                      |
| **AUT14R9**  | Token truncation **must** log dropped layers.                                  |
| **AUT14R10** | Cost exceed → pause AUT01 — Human Review to extend.                            |
| **AUT14R11** | Max 3 API retries — then fallback.                                             |
| **AUT14R12** | Fallback **must** log model switch + reason.                                   |
| **AUT14R13** | Rate limit **must not** cascade to platform execution.                         |
| **AUT14R14** | Cache hit **must** emit audit record.                                          |
| **AUT14R15** | PII responses **never** cached without redaction.                              |
| **AUT14R16** | OCR session **never** spans tenants/projects without re-bind.                  |
| **AUT14R17** | Model confidence **never** sole authority — RA L0–L5.                          |
| **AUT14R18** | Reasoning Trace **sealed** in RA before Decision.                              |
| **AUT14R19** | OCR **never** emits sealed Decision — Human L5 only.                           |
| **AUT14R20** | Tools **only** from DEV24 registry.                                            |
| **AUT14R21** | Invalid response **never** forwarded without validation.                       |
| **AUT14R22** | Recovery **must** produce OCR Recovery Report.                                 |
| **AUT14R23** | Production default `store: false` unless approved.                             |
| **AUT14R24** | API key **never** in repo · prompts · logs · clients.                          |
| **AUT14R25** | AUT14 **fully compatible** with AUT01 — OCR proposes · AUT01 executes.         |

**Status:** Frozen — public OpenAI Cognitive Runtime contract changes require EDR + AUT14 amendment.

---

## 27. Compatibility with AUT-01

| AUT01 concept       | AUT14 relationship                                         |
| ------------------- | ---------------------------------------------------------- |
| **AEC cycle**       | OCR provides planning/reasoning input — not execution      |
| **Tool selection**  | GPT proposes · DEV24 authorizes · IMP10 executes           |
| **Validation gate** | OCR Response Validation before AUT01 receives tool results |
| **Autonomy tiers**  | OCR cost/rate limits respect AUT01 pause — AUT14R10        |
| **Audit**           | OCR Audit + AUT AAP linked via correlation_id              |
| **Human Review**    | OCR escalates · AUT01 enters HumanReview state             |
| **AUT01R1–R20**     | AUT14 executes cognitively only — AUT14R25                 |

**Declaration:** AUT14 is the **cognitive inference runtime**. AUT01 is the **execution runtime**. Together: _GPT reasons → PE AI Studio validates & executes_.

---

## 28. Integration Index

| Document                                                                                                                      | Integration                     |
| ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Autonomous Execution Architecture](AUTONOMOUS_EXECUTION_ARCHITECTURE.md)                                                     | Execution parent — AUT01        |
| [Reasoning Architecture](REASONING_ARCHITECTURE.md)                                                                           | Reasoning authority — RA        |
| [Briefing Intelligence Architecture](BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                                                   | Context source — DOC01          |
| [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md)                                                                           | System parent — CA-01           |
| [AI Platform Architecture](../AI_PLATFORM_ARCHITECTURE.md)                                                                    | Provider layer                  |
| [Tool Invocation Architecture](../development/TOOL_INVOCATION_ARCHITECTURE.md)                                                | Tool execution — DEV24          |
| [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) | IMP10                           |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | IMP03                           |
| [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                 | IMP11                           |
| [Rhino Autonomous Agent Architecture](RHINO_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                                 | Execution target — AUT02        |
| [Grasshopper Autonomous Agent Architecture](GRASSHOPPER_AUTONOMOUS_AGENT_ARCHITECTURE.md)                                     | Execution target — AUT03        |
| [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md)                                                          | LLM adapter — ENG05             |
| [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md)                                                              | Key policy — ENG09              |
| [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md)                                                    | Traces — ENG10                  |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                           | #127                            |
| [Software Orchestrator Architecture](SOFTWARE_ORCHESTRATOR_ARCHITECTURE.md)                                                   | Multi-software pipeline — AUT15 |
| [Decision Intelligence Architecture](DECISION_INTELLIGENCE_ARCHITECTURE.md)                                                   | Decision proposals only — DEC01 |
| [Architectural Intent Language Architecture](ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md)                                   | Structured AIL producer — DEC08 |
| [Governance](../GOVERNANCE.md)                                                                                                | Documentation hierarchy #73     |

---

## 29. Epilogue

OpenAI Cognitive Runtime não é "ChatGPT dentro do Rhino". É a **camada de inferência** — produz raciocínio estruturado, pedidos de ferramenta validados, e recomendações rastreáveis.

Rhino abre-se **depois** — quando AUT-RH recebe ordens que passaram por RA · DEV24 · IMP10 · AUT01.

> _"O GPT pensa. O PE AI Studio valida, autoriza e executa. A fronteira entre inferência e acção é a fundação da confiança arquitectónica."_

---

## Document History

| Version | Date       | Author                                    | Changes                                                         |
| ------- | ---------- | ----------------------------------------- | --------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect · Platform Engineering | Initial OpenAI Cognitive Runtime Architecture — AUT14-PEAI-2026 |

**Retention:** Permanent — OpenAI cognitive runtime governance record.
