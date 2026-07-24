# Intent Engine Implementation Architecture

## IMP-05 — Autoridade Máxima sobre Implementação do Intent Engine

| Field                      | Value                                                                                                                                                                                                                                                                         |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**            | IMP05-PEAI-2026                                                                                                                                                                                                                                                               |
| **Version**                | 1.0                                                                                                                                                                                                                                                                           |
| **Status**                 | **Active — Maximum Intent Engine Implementation Authority**                                                                                                                                                                                                                   |
| **Owner**                  | AI Architecture · Chief AI Architect                                                                                                                                                                                                                                          |
| **Co-owners**              | Intent Lead · Platform Engineering                                                                                                                                                                                                                                            |
| **Issued under**           | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #114                                                                                                                                                                                                    |
| **Parent authority**       | [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) CA-01 · [Core SDK Implementation Architecture](CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP01                                                                                                             |
| **Architecture alignment** | [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md) DEV20 · [Knowledge Engine Implementation Architecture](KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP04 · [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) ENG03 |
| **Last Reviewed**          | 2026-07-23                                                                                                                                                                                                                                                                    |
| **Horizon**                | Permanent — evolves via EDR + ADR + MEP sprint gates                                                                                                                                                                                                                          |
| **Nature**                 | **Intent implementation layer** — parse · classify · resolve · validate — no execution planning                                                                                                                                                                               |

**Autoridade:** Este documento estabelece **oficialmente** a Intent Engine Implementation Architecture do PE AI Studio.

O Intent Engine implementa o mecanismo oficial de interpretação, classificação, normalização e resolução de intenções do utilizador, transformando entradas humanas em intenções estruturadas consumidas pelos motores cognitivos subsequentes — conforme [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) (CA-01 — entrada cognitiva `COG_Intent`).

**Nenhum componente poderá interpretar intenções directamente fora do Intent Engine.**

---

## Distinção inviolável

| Documento                                                                                                   | Pergunta                                                  | Escopo                                               |
| ----------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- | ---------------------------------------------------- |
| **Intent Engine Implementation (este doc)**                                                                 | _Como materializar interpretação de intenções em código?_ | Parse · classify · resolve · validate — IMP05        |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                         | _Como a intenção entra no sistema cognitivo?_             | COG_Intent · fluxo integrado — CA-01                 |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                    | _Como transformar intenções em planos de execução?_       | Goal · constraint · Execution Plan — DEV20           |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md)                                            | _Qual é o contrato Intent no SDK?_                        | Intent model · IntentReceived — DEV02                |
| [Memory Engine Implementation Architecture](MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | _Como persistir memória?_                                 | Context input — IMP03                                |
| [Knowledge Engine Implementation Architecture](KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | _Como consultar conhecimento?_                            | Context enrichment — IMP04                           |
| [Planning Architecture](../development/PLANNING_ARCHITECTURE.md)                                            | _Como planear a partir de intenções resolvidas?_          | Planning graph — DEV21                               |
| [Briefing Intelligence Architecture](../architecture/BRIEFING_INTELLIGENCE_ARCHITECTURE.md)                 | _Como compreender briefings de projecto?_                 | Pipeline cognitivo · inferência · estratégia — DOC01 |
| [Architectural Intent Language Architecture](../architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) | _Como serializar intenção canónica?_                      | AIL output target — DEC08                            |

**Regra de fronteira:** IMP05 **produz** `Intent` normalizado · validado · com confiança. DEV20 **consome** `Intent` resolvido e **produz** `Execution Plan`. DOC01 **compreende briefings** e **alimenta** IMP05 com intenções estruturadas — não substitui IMP05. Nenhuma plataforma interpreta linguagem natural — DEV20R3 · IMP05R9.

---

## Princípio Oficial

> _"O Intent Engine implementa o mecanismo oficial de interpretação de intenções do PE AI Studio, transformando entradas humanas em intenções estruturadas, validadas e rastreáveis para todos os motores cognitivos da plataforma."_

---

## Official Intent Engine Graph

O **Intent Engine Implementation Graph (INT-IMP Graph)** — node type `INT_IMP_*`:

```
Architecture Release 1.0 (AR01)
    ↓
Cognitive Architecture (CA-01) — COG_Intent entry
    ↓
Human input · Conversation (DEV28) · Session (DEV27)
    ↓
Intent Engine Implementation Architecture (IMP05)
    ↓
Intent Kernel · Manager · Registry · Parser · Classifier · Resolver
    ↓
Context Resolver · Confidence Engine · Policy Manager · Validator
    ↓
Core SDK Intent API (DEV02 · IMP01)
    ↓
Intent Orchestration (DEV20) — Execution Plan only
    ↓
Planning · Workflow · Runtime (DEV21 · DEV26 · DEV03)
```

---

## 1. Mission

Materializar o mecanismo oficial de **compreensão de intenção** da plataforma, garantindo consistência, rastreabilidade e reprodutibilidade da interpretação das solicitações dos utilizadores.

**Baseline actual (Sprint 2):** No `packages/intent/` · `src/atlas/intent_engine/` scaffold only (4-layer BC placeholder) · access via Intent API contract only (not implemented) · **173 tests** via `make ci` · no `tests/contract/intent/` yet.

---

## 2. Scope

| Domain                      | IMP05 authority                             |
| --------------------------- | ------------------------------------------- |
| **Intent Engine**           | Subsystem orchestration · public APIs       |
| **Intent Registry**         | Types · classifiers · policy refs — IMP05R7 |
| **Intent Parser**           | Normalized parse output — IMP05R6           |
| **Intent Classifier**       | Context-aware classification — IMP05R2      |
| **Intent Resolver**         | Deterministic resolution — IMP05R4          |
| **Intent Validator**        | Schema · policy · publish gate — IMP05R8    |
| **Intent Context Resolver** | Session · memory · knowledge enrichment     |
| **Intent Confidence**       | Measurable confidence — IMP05R3             |
| **Intent Policies**         | Interpretation rules — IMP05R5              |
| **Intent Versioning**       | Versioned intent catalog — IMP05R7          |

---

## 3. Components

| Component                    | Responsibility                                          | Sprint 2 status                       |
| ---------------------------- | ------------------------------------------------------- | ------------------------------------- |
| **Intent Kernel**            | Subsystem entry · coordinates managers                  | Planned `packages/intent/core/`       |
| **Intent Manager**           | Acquisition · publication orchestration                 | Planned                               |
| **Intent Registry**          | Intent types · classifiers · catalog versions — IMP05R7 | Planned                               |
| **Intent Parser**            | Raw input → normalized Intent Candidate — IMP05R6       | Planned `packages/intent/parser/`     |
| **Intent Classifier**        | Candidate → Intent Classification — IMP05R2             | Planned `packages/intent/classifier/` |
| **Intent Resolver**          | Classification → resolved Intent — IMP05R4              | Planned `packages/intent/resolver/`   |
| **Intent Validator**         | Pre-publish validation — IMP05R8                        | Planned `packages/intent/validation/` |
| **Intent Context Resolver**  | Memory · knowledge · session context — IMP05R2          | Planned `packages/intent/context/`    |
| **Intent Confidence Engine** | Score · threshold · explain — IMP05R3                   | Planned `packages/intent/core/`       |
| **Intent Policy Manager**    | Register · evaluate interpretation policies — IMP05R5   | Planned                               |
| **Intent Migration Manager** | Catalog migration · rollback — IMP05R11                 | Planned `packages/intent/storage/`    |

Reference: [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md) — `Intent` model · Intent Pipeline · `IntentReceived` event.

---

## 4. Models

### 4.1 Intent Model

| Field               | Definition                                  |
| ------------------- | ------------------------------------------- |
| **Intent ID**       | `INT-{namespace}-{uuid}` — IMP05R1          |
| **Type**            | From Intent Registry — versioned — IMP05R7  |
| **Normalized text** | Parser output — IMP05R6                     |
| **Scope**           | Session · Project · Platform                |
| **Status**          | Candidate · Resolved · Published · Rejected |
| **Confidence**      | Intent Confidence Score — IMP05R3           |

**Rule IMP05R1:** Toda intenção deve ser representada pelo Intent Model oficial — no ad-hoc intent structs outside engine.

### 4.2 Intent Classification

| Field                  | Definition                                          |
| ---------------------- | --------------------------------------------------- |
| **Classification ID**  | `INT-CLS-{uuid}`                                    |
| **Primary type**       | Registry type ref                                   |
| **Secondary tags**     | Optional multi-label                                |
| **Context hash**       | Session + memory + knowledge snapshot ref — IMP05R2 |
| **Classifier version** | Registry version — reproducibility                  |

### 4.3 Intent Candidate

| Field                 | Definition                                |
| --------------------- | ----------------------------------------- |
| **Candidate ID**      | `INT-CAND-{uuid}`                         |
| **Raw input**         | Original human input (immutable)          |
| **Normalized tokens** | Parser output — IMP05R6                   |
| **Language**          | Detected locale                           |
| **Source channel**    | CLI · API · Conversation · Platform event |

### 4.4 Intent Resolution

| Field                 | Definition                                       |
| --------------------- | ------------------------------------------------ |
| **Resolution ID**     | `INT-RES-{uuid}`                                 |
| **Input fingerprint** | Hash(raw + context) — IMP05R4                    |
| **Resolved Intent**   | Official Intent Model instance                   |
| **Resolution trace**  | Parser · classifier · resolver steps             |
| **Determinism key**   | Registry version + policy version + context hash |

### 4.5 Intent Context

| Field               | Definition                           |
| ------------------- | ------------------------------------ |
| **Session ref**     | DEV27 session ID                     |
| **Project ref**     | Active project scope                 |
| **Memory slice**    | Working memory refs — IMP03 read API |
| **Knowledge slice** | Relevant entities — IMP04 query API  |
| **Constraint refs** | Active policies · user constraints   |

### 4.6 Intent Confidence Score

| Field           | Definition                                     |
| --------------- | ---------------------------------------------- |
| **Score**       | 0.0–1.0 — IMP05R3                              |
| **Components**  | Parser · classifier · context · policy weights |
| **Threshold**   | Policy-defined minimum for publish             |
| **Explanation** | Human-readable confidence breakdown            |

### 4.7 Intent Metadata

| Field              | Required                          |
| ------------------ | --------------------------------- |
| `provenance`       | Yes — actor · channel · timestamp |
| `policy_refs`      | Applied policies — IMP05R5        |
| `registry_version` | Yes — IMP05R7                     |
| `trace_id`         | Correlation — ENG10               |
| `confidence`       | Yes — IMP05R3                     |

### 4.8 Intent Version

| Field               | Definition                                |
| ------------------- | ----------------------------------------- |
| **Catalog version** | Monotonic registry semver                 |
| **Migration ref**   | Migration Manager plan ID                 |
| **Compatibility**   | Backward-compatible resolution — IMP05R11 |

---

## 5. Pipelines

### 5.1 Intent acquisition pipeline

```
Human input · API · Conversation event
    ↓
Intent Manager — acquire raw input
    ↓
Assign Candidate ID · immutable raw store
    ↓
Emit IntentReceived (DEV02 · Event Bus)
```

### 5.2 Intent parsing pipeline

```
Raw input (Intent Candidate)
    ↓
Intent Parser — tokenize · normalize (IMP05R6)
    ↓
Language detection · channel metadata
    ↓
Normalized Candidate output
```

**Rule IMP05R6:** Todo parser deverá produzir saída normalizada — stable token form for same semantic input.

### 5.3 Intent classification pipeline

```
Normalized Candidate
    ↓
Intent Context Resolver — session · memory · knowledge (IMP05R2)
    ↓
Intent Classifier — primary type + tags
    ↓
Intent Confidence Engine — preliminary score (IMP05R3)
    ↓
Intent Classification record
```

**Rule IMP05R2:** Nenhuma classificação poderá ignorar o contexto disponível — empty context requires explicit `context_unavailable` flag.

### 5.4 Context enrichment pipeline

```
Session context (DEV27)
    ↓
Memory read — working · episodic slice (IMP03 · IMemoryService)
    ↓
Knowledge query — relevant entities (IMP04 · IKnowledgeService)
    ↓
Intent Context assembly
    ↓
Attach to Classification · Resolution
```

### 5.5 Intent resolution pipeline

```
Intent Classification + Intent Context
    ↓
Intent Resolver — map to registry type (IMP05R4)
    ↓
Intent Policy Manager — evaluate policies (IMP05R5)
    ↓
Intent Confidence Engine — final score (IMP05R3)
    ↓
Resolved Intent (official Intent Model)
```

**Rule IMP05R4:** Toda resolução deverá ser determinística para a mesma entrada e contexto — same fingerprint → same Intent ID + fields.

### 5.6 Validation pipeline

```
Resolved Intent
    ↓
Intent Validator — schema · policy · confidence threshold (IMP05R8)
    ↓
Pass → publish path
    ↓
Fail → reject + audit trace
```

**Rule IMP05R8:** Toda intenção publicada deverá ser validada — no downstream consumption of unvalidated intents.

### 5.7 Normalization pipeline

```
Validated Resolved Intent
    ↓
Canonical field ordering · type coercion
    ↓
Official Intent Model instance — IMP05R1
    ↓
Attach Intent Metadata
```

### 5.8 Publication pipeline

```
Validated · normalized Intent
    ↓
Intent Manager — register in Intent Registry
    ↓
Emit IntentResolved · IntentPublished events
    ↓
Handoff to Intent Orchestration (DEV20) — structured Intent only
```

**Rule IMP05R9:** Nenhum consumidor poderá interpretar directamente entradas humanas — DEV20 · Planning · Runtime consume published Intent only.

### 5.9 Versioning pipeline

```
Registry schema / classifier version bump
    ↓
Intent Migration Manager — plan + rollback (IMP05R11)
    ↓
Dry-run resolution on golden fixtures
    ↓
Publish new catalog version — IMP05R7
    ↓
Consistency Report
```

Reference: [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md) · IOG Graph consumes published Intent.

---

## 6. Public APIs

| API                           | Consumers                | Contract                              |
| ----------------------------- | ------------------------ | ------------------------------------- |
| **Intent API**                | Core SDK · applications  | Parse · resolve · publish — IMP05R1   |
| **Intent Classification API** | Diagnostics · audit      | Classify · explain                    |
| **Intent Resolution API**     | DEV20 · internal engines | Resolve · trace — IMP05R4             |
| **Intent Registry API**       | Platform diagnostics     | Types · versions · policies — IMP05R7 |
| **Intent Context API**        | Context enrichment       | Assemble · refresh context slice      |
| **Intent Validation API**     | Pre-publish gate         | Validate · reject reasons — IMP05R8   |

**Exposure path:** Intent API (DEV02) → Intent Engine (IMP05) → Intent Orchestration (DEV20) — apps never call `packages/intent/` directly · never parse NL locally — IMP05R9.

Reference: [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md) · IntentService producer path via Core SDK.

---

## 7. Package Map

```
packages/intent/
├── core/               # Intent Kernel · Manager · Registry · Confidence · Policy
├── parser/             # Intent Parser · normalizers
├── classifier/         # Intent Classifier · strategy registry
├── resolver/           # Intent Resolver · deterministic mapping
├── context/            # Intent Context Resolver
├── validation/         # Intent Validator
└── storage/            # Catalog persistence · Migration Manager
```

### 7.1 Dependency tiers

| Package                                             | May depend on                                                                       |
| --------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **packages/intent/**                                | IMP01 T0 · IMP03/IMP04 public read APIs · DEV02 models                              |
| **packages/core-sdk/**                              | Delegates intent interpretation to `packages/intent/`                               |
| **packages/core-sdk/intent-orchestration/** (DEV20) | **Must NOT** parse NL — consumes published Intent only                              |
| **Apps · plugins · platforms**                      | **Forbidden** direct `packages/intent/` · **Forbidden** NL interpretation — IMP05R9 |

Reference: [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) · [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md).

### 7.2 Sprint 2 transitional note

| Current code                      | Relationship to IMP05                                                                                |
| --------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `src/atlas/intent_engine/`        | ATLAS BC scaffold — domain placeholder — **not** IMP05 engine — migrate to `packages/intent/` MEP S9 |
| `src/atlas/intent_engine/domain/` | IntentCollection AR planned S9 — separate from interpretation pipeline                               |
| No Intent API implementation      | DEV02 contract only                                                                                  |
| Makefile interim CLI              | No intent pipeline                                                                                   |

---

## 8. Implementation Strategy

### 8.1 Structured Intent Model

Single canonical Intent Model — IMP05R1. All pipeline stages produce or consume typed records — no stringly-typed intent passing.

### 8.2 Deterministic resolution pipeline

Resolution fingerprint = hash(raw + context + registry_version + policy_version) — IMP05R4. Golden fixtures in CI enforce reproducibility.

### 8.3 Context-aware classification

Context Resolver mandatory before Classifier — IMP05R2. Explicit handling when memory/knowledge unavailable.

### 8.4 Confidence scoring

Every published Intent carries Intent Confidence Score — IMP05R3. Policy Manager defines minimum thresholds per intent type.

### 8.5 Versioned intent definitions

Intent Registry catalog semver — IMP05R7. Migration Manager for breaking classifier changes — IMP05R11.

### 8.6 Policy-based validation

All interpretation policies registered in Policy Manager — IMP05R5. Validator enforces policy compliance before publish — IMP05R8.

---

## 9. Test Strategy

Aligned with [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG07:

| Test type          | Scope                                      | Location                                   | Gate           |
| ------------------ | ------------------------------------------ | ------------------------------------------ | -------------- |
| **Unit**           | Parser · classifier · resolver · validator | `tests/unit/intent/`                       | PR blocking    |
| **Integration**    | Full pipeline · context enrichment         | `tests/integration/intent/`                | PR blocking    |
| **Contract**       | Intent API · public APIs — IMP05R10        | `tests/contract/intent/`                   | PR blocking    |
| **Classification** | Context-aware accuracy · IMP05R2           | `tests/integration/intent/classification/` | PR blocking    |
| **Resolution**     | Determinism — IMP05R4                      | `tests/integration/intent/resolution/`     | PR blocking    |
| **Consistency**    | Catalog version · migration                | `tests/integration/intent/consistency/`    | Nightly        |
| **Performance**    | Parse · classify latency                   | `tests/performance/intent/`                | QG-09 advisory |
| **Regression**     | Golden fixture suite                       | `tests/regression/intent/`                 | PR blocking    |

### 9.1 Coverage targets

| Module                                | Target             | Activation |
| ------------------------------------- | ------------------ | ---------- |
| **core · parser · resolver**          | ≥ 85%              | S9         |
| **classifier · context · validation** | ≥ 80%              | S9         |
| **IMP05R compliance**                 | Rule mapping tests | S9         |

Reference: [Testing Strategy](../testing/TESTING_STRATEGY.md) · ENG06 minimum coverage.

---

## 10. Artefacts

| Artefact                     | Location                             | Owner             |
| ---------------------------- | ------------------------------------ | ----------------- |
| **Intent Manifest**          | `packages/intent/manifest.yaml`      | Intent Lead       |
| **Intent Registry**          | Runtime + export API                 | Intent Manager    |
| **Intent Catalog**           | Versioned type definitions — IMP05R7 | Intent Registry   |
| **Intent Resolution Report** | Per resolution run — IMP05R4 trace   | Intent Resolver   |
| **Classification Report**    | Per classification run               | Intent Classifier |
| **Consistency Report**       | Migration · catalog audit            | Migration Manager |

Reference: [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md) Official Artifacts · Orchestration consumes published Intent.

---

## 11. Implementation Readiness Checklist

| Item                           | Sprint 2 status     |
| ------------------------------ | ------------------- |
| □ `packages/intent` created    | Not started         |
| □ Intent Manager implemented   | Not started         |
| □ Parser implemented           | Not started         |
| □ Classifier implemented       | Not started         |
| □ Resolver implemented         | Not started         |
| □ Context Resolver implemented | Not started         |
| □ Public APIs documented       | DEV02 contract only |
| □ Unit tests                   | Not started         |
| □ Classification tests         | Not started         |
| □ Resolution tests             | Not started         |
| □ Coverage per ENG06           | Not started         |
| □ Compatibility validated      | Documentation only  |

**Activation gate:** MEP S9 — Intent Engine GA requires all items checked · IMP03/IMP04 context APIs recommended prerequisite.

---

## 12. Integration with Engineering Stack

| Layer             | Integration                                                 |
| ----------------- | ----------------------------------------------------------- |
| **CA-01**         | Cognitive Architecture — COG_Intent entry                   |
| **CA-02 → CA-06** | Downstream cognitive stack consumes published Intent        |
| **DEV02**         | Intent model · Intent API · Event Bus                       |
| **DEV03**         | Runtime hosts Intent API via IMP02                          |
| **DEV20**         | Intent Orchestration — Execution Plan from published Intent |
| **DEV27–28**      | Session · Conversation input channels                       |
| **IMP01**         | DI · Event Bus · Intent API wiring                          |
| **IMP02**         | Runtime lifecycle · health                                  |
| **IMP03**         | Memory context enrichment — read API                        |
| **IMP04**         | Knowledge context enrichment — query API                    |
| **ENG03**         | `packages/intent/` T1                                       |
| **ENG06–07**      | Gates · test layout                                         |
| **ENG10–11**      | Resolution traces · parse latency                           |
| **DEV30**         | Public contract preservation — DEV30R12                     |

---

## 13. Activation Timeline (MEP)

| Sprint           | Gate                                         | Intent deliverable                          |
| ---------------- | -------------------------------------------- | ------------------------------------------- |
| **S2 (current)** | Scaffold only                                | `src/atlas/intent_engine/` placeholder      |
| **S8**           | `packages/intent/core/` · Manager · Registry | IMP05R1 · IMP05R7                           |
| **S8**           | Parser · normalizers                         | IMP05R6 · contract tests — IMP05R10         |
| **S9**           | Classifier · Resolver · Context              | IMP05R2 · IMP05R4                           |
| **S9**           | Validator · Confidence · Policy              | IMP05R3 · IMP05R5 · IMP05R8                 |
| **S9**           | DEV20 handoff integration                    | IMP05R9 · classification + resolution tests |
| **S10**          | Migration Manager · catalog versioning       | IMP05R7 · IMP05R11                          |
| **S11**          | Parse/classify perf gate                     | QG-09                                       |

---

## 14. Rules

| Rule         | Statement                                                                                                                                     |
| ------------ | --------------------------------------------------------------------------------------------------------------------------------------------- |
| **IMP05R1**  | Toda intenção deve ser representada pelo Intent Model oficial.                                                                                |
| **IMP05R2**  | Nenhuma classificação poderá ignorar o contexto disponível.                                                                                   |
| **IMP05R3**  | Toda intenção deverá possuir nível de confiança mensurável.                                                                                   |
| **IMP05R4**  | Toda resolução deverá ser determinística para a mesma entrada e contexto.                                                                     |
| **IMP05R5**  | Toda política de interpretação deverá ser registrada.                                                                                         |
| **IMP05R6**  | Todo parser deverá produzir saída normalizada.                                                                                                |
| **IMP05R7**  | Todo catálogo de intenções deverá ser versionado.                                                                                             |
| **IMP05R8**  | Toda intenção publicada deverá ser validada.                                                                                                  |
| **IMP05R9**  | Nenhum consumidor poderá interpretar directamente entradas humanas.                                                                           |
| **IMP05R10** | Toda API pública deverá possuir testes de contrato.                                                                                           |
| **IMP05R11** | Toda alteração deverá preservar compatibilidade arquitetural.                                                                                 |
| **IMP05R12** | A Intent Engine Implementation permanece compatível com CA-01→CA-06 · DEV01→DEV30 · AR01 · ENG01→ENG12 · IMP01→IMP04 — zero breaking changes. |

**Status:** Frozen — public Intent API changes require EDR + IMP05 amendment.

---

## 15. Compatibility Declaration

| Scope               | Reference                    | Relationship                            |
| ------------------- | ---------------------------- | --------------------------------------- |
| **CA-01 → CA-06**   | Cognitive architecture stack | IMP05 implements intent entry           |
| **DEV-01 → DEV-30** | Development architecture     | Intent API · orchestration handoff      |
| **DEV02**           | Core SDK                     | Intent model · public API               |
| **DEV20**           | Intent Orchestration         | Consumes published Intent — no NL parse |
| **AR01**            | Architecture Release 1.0     | No frozen contract changes              |
| **ENG01 → ENG12**   | Engineering stack            | Quality · perf · observability          |
| **IMP01 → IMP04**   | Implementation stack         | DI · runtime · memory · knowledge       |
| **DEV30R12**        | Baseline compatibility       | Public API stability                    |

**Compatível integralmente com CA-01→CA-06 · DEV-01→DEV-30 · AR01 · ENG01→ENG12 · IMP01→IMP04. Não altera contratos públicos. Implementa exclusivamente o Intent Engine. Conforme DEV30R12.**

---

## 16. Integration

| Document                                                                                                    | Integration                       |
| ----------------------------------------------------------------------------------------------------------- | --------------------------------- |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                         | COG_Intent entry — CA-01          |
| [Architectural Intent Language Architecture](../architecture/ARCHITECTURAL_INTENT_LANGUAGE_ARCHITECTURE.md) | AIL serialization target — DEC08  |
| [Intent Orchestration Architecture](../development/INTENT_ORCHESTRATION_ARCHITECTURE.md)                    | Execution Plan consumer — DEV20   |
| [Core SDK Architecture](../development/CORE_SDK_ARCHITECTURE.md)                                            | Intent model · pipeline — DEV02   |
| [Core SDK Implementation Architecture](CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md)                             | Wiring — IMP01                    |
| [Runtime Implementation Architecture](RUNTIME_IMPLEMENTATION_ARCHITECTURE.md)                               | Host — IMP02                      |
| [Memory Engine Implementation Architecture](MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)                   | Context memory — IMP03            |
| [Knowledge Engine Implementation Architecture](KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)             | Context knowledge — IMP04         |
| [Session Architecture](../development/SESSION_ARCHITECTURE.md)                                              | Session context — DEV27           |
| [Conversation Architecture](../development/CONVERSATION_ARCHITECTURE.md)                                    | Input channel — DEV28             |
| [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md)                                              | Registry — ENG03                  |
| [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md)                                              | Test matrix — ENG07               |
| [Architecture Baseline](../development/ARCHITECTURE_BASELINE_GOVERNANCE.md)                                 | DEV30                             |
| [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md)                                     | AR01                              |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                                              | Workflow                          |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                          | Execution                         |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)                                                    | Tier-1 gate                       |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                         | #114                              |
| [Workflow Engine Implementation Architecture](WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md)               | Published Intent consumer — IMP06 |

### Ownership matrix

| Topic                                         | Owner                                               |
| --------------------------------------------- | --------------------------------------------------- |
| **Intent Engine Implementation Architecture** | **IMP05 (this doc)**                                |
| **Intent Manager · Parser · Resolver**        | Intent Lead · AI Architecture                       |
| **Classifier · Confidence Engine**            | AI Architecture                                     |
| **Context Resolver**                          | Platform Engineering · Memory/Knowledge integration |
| **Policy Manager · Registry**                 | Chief AI Architect                                  |
| **Contract · classification tests**           | Test Architect                                      |
| **Parse/classify performance**                | Performance Lead · ENG11                            |

---

## 17. Epilogue

Intenção não é texto bruto — é **entrada cognitiva estruturada** que inicia todo o fluxo inteligente da plataforma.

Com IMP05, o PE AI Studio possui package map oficial, pipelines de interpretação determinísticos, confidence discipline, catalog versioning e test strategy completa — **nenhum componente interpreta entradas humanas fora do Intent Engine**.

> _"O Intent Engine implementa o mecanismo oficial de interpretação de intenções do PE AI Studio, transformando entradas humanas em intenções estruturadas, validadas e rastreáveis para todos os motores cognitivos da plataforma."_

**Objetivo final:** Materializar o subsistema oficial de interpretação de intenções do PE AI Studio como a porta de entrada cognitiva para os mecanismos de workflow, planejamento e execução.

---

## Document History

| Version | Date       | Author                        | Changes                                                             |
| ------- | ---------- | ----------------------------- | ------------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Intent Lead · AI Architecture | Initial Intent Engine Implementation Architecture — IMP05-PEAI-2026 |

**Retention:** Permanent — intent implementation governance record.  
**Distribution:** All engineering; Intent Lead · AI Architecture · audit on request.
