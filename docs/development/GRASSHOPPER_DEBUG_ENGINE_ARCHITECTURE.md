# Grasshopper Debug Engine Architecture

## Grasshopper Debug Engine — Diagnóstico e Depuração Paramétrica GDM · PSG

| Field                    | Value                                                                                                                                                                                                                                                           |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**          | DEV19-PEAI-2026                                                                                                                                                                                                                                                 |
| **Version**              | 1.0                                                                                                                                                                                                                                                             |
| **Status**               | **Active — Maximum Grasshopper Debug Engine Authority**                                                                                                                                                                                                         |
| **Owner**                | Chief Software Architect · Chief AI Architect                                                                                                                                                                                                                   |
| **Co-owners**            | CTO · Chief Product Architect                                                                                                                                                                                                                                   |
| **Issued under**         | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                                                                                                                                                             |
| **Parent authority**     | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV08 · [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV02                                                                                                                       |
| **Schema authority**     | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV09 · [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV10 · [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV13 |
| **Execution alignment**  | [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV12 — failure localization                                                                                                                                            |
| **Evaluation alignment** | [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV18 — quality vs failure diagnosis                                                                                                                                    |
| **Cognitive alignment**  | [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE — behavior spec                                                                                                                                                                |
| **Last Reviewed**        | 2026-07-23                                                                                                                                                                                                                                                      |
| **Horizon**              | Permanent — evolves via ADR + versioned amendment only                                                                                                                                                                                                          |
| **Nature**               | **Parametric diagnosis layer** — failures → explainable knowledge + repair plans — read-only — platform-independent                                                                                                                                             |

**Autoridade:** Este documento define **oficialmente o Grasshopper Debug Engine** — sistema de **diagnóstico e depuração paramétrica** que detecta, explica, localiza e propõe correções para falhas estruturais, semânticas e computacionais **sem modificar a definição**.

**Distinção inviolável:**

| Documento                                                                                   | Pergunta                              | Escopo                                              |
| ------------------------------------------------------------------------------------------- | ------------------------------------- | --------------------------------------------------- |
| **Debug Engine (este doc)**                                                                 | _Como diagnosticar e depurar falhas?_ | Detection, classification, repair plans — read-only |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)     | _Como avaliar qualidade geral?_       | Metrics, quality score — DEV18                      |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) | _Como sintetizar definições?_         | GDM + PSG composition — DEV17                       |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)                 | _Como a IA deve pensar sobre GH?_     | Cognitive behavior — GHIE                           |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                           | _Onde nasce a intenção de depurar?_   | Reasoning, planning — DEV02                         |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)       | _Como aplicar correções no canvas?_   | Transactions, mutations — DEV16                     |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)     | _Como o grafo executa?_               | Scheduling, resolution — DEV12                      |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                   | _Onde está a UI?_                     | `debugging/` bridge — DEV08 — **no cognition**      |

**Regras de isolamento:**

- **Nenhum** diagnóstico modifica a definição — DEV19R1
- **Toda** análise de diagnóstico utiliza **PSG** — DEV19R6
- Toda comunicação **exclusivamente via Runtime** — DEV19R7
- **Nenhuma** lógica depende directamente da API Grasshopper — DEV19R8
- Analysis Engine **avalia** qualidade; Debug Engine **diagnostica falhas** — separação DEV18/DEV19
- Repair Planner **propõe** patches GDM; Command Engine **aplica** — separação DEV19/DEV16

---

## Princípio Fundamental

O Grasshopper Debug Engine transforma **inconsistências e falhas** em definições paramétricas — estruturais, semânticas, computacionais — em **conhecimento explicável** e **planos de correção** que preservam GDM, entregues via Runtime sem mutação directa.

Compreende **GDM**, **PSG**, **PCM**, telemetria de **execução** e **contexto paramétrico** — não GUIDs Grasshopper, não tipos nativos GH, não canvas mutation.

---

## Princípio Arquitetural Oficial

> _"O Grasshopper Debug Engine constitui o sistema oficial de diagnóstico do PE AI Studio, transformando inconsistências estruturais, semânticas e computacionais em conhecimento explicável e planos de correção, preservando a separação entre diagnóstico, execução e cognição."_

---

## Official Artifacts

| Artefacto              | Definição                                                       |
| ---------------------- | --------------------------------------------------------------- |
| **Debug Manifest**     | Schema version, detectors registry, pipeline refs               |
| **Diagnostic Report**  | Consolidated findings — DEV19R9                                 |
| **Issue Catalog**      | Classified issues — DEV19R2                                     |
| **Localization Map**   | GDM node/edge + PSG op refs — failure location                  |
| **Explanation Bundle** | Human-readable failure narratives — DEV19R3                     |
| **Repair Plan**        | Proposed GDM-preserving corrections — DEV19R5 — **non-applied** |
| **Validation Report**  | Repair Plan validation — DEV19 Validation Engine                |
| **Debug Audit**        | Conformidade DEV19R — traceability — DEV19R10                   |
| **Debug Timeline**     | Ordered debug steps — DEV19R4                                   |

---

## Official Debug Graph

O **Grasshopper Debug Graph (GDE Graph)** — node type `GDE_*`:

```
GDM Definition + PSG (+ failure context)
    ↓
Runtime
    ↓
Debug Engine (DEV19)
    ↓
Diagnostic Report + Repair Plan (proposed)
    ↓
Validation · Audit
    ↓
Runtime
    ↓
Core SDK (reasoning) · Command Engine (optional apply) · Platform UI (DEV08)
```

---

## Parametric Stack Position

| Layer         | DEV              | Debug role                                               |
| ------------- | ---------------- | -------------------------------------------------------- |
| Platform      | DEV08            | UI bridge — `debugging/` — triggers Runtime only         |
| Perception    | DEV14            | Failure events, execution errors                         |
| Context       | DEV15            | Context in diagnostic reports                            |
| Synthesis     | DEV17 Generation | Upstream — may produce defects to debug                  |
| Evaluation    | DEV18 Analysis   | Quality baseline — Debug focuses on **failures**         |
| **Diagnosis** | **DEV19 Debug**  | **Detect → explain → repair plan**                       |
| Structure     | DEV09 GDM        | Input + Repair Plan output schema — DEV19R5              |
| Semantics     | DEV10 PSG        | **Required** — DEV19R6                                   |
| Execution     | DEV12            | Execution Inspector input                                |
| Components    | DEV13 PCM        | Constraint and port contract checks                      |
| Actuation     | DEV16            | Applies Repair Plan **only after** Runtime authorization |
| Cognition     | DEV02 + GHIE     | Consumes diagnostics — not in engine                     |

---

## 1. Mission

Detectar, explicar, localizar e propor correções para **falhas estruturais**, **semânticas** e **computacionais** em definições paramétricas.

**Objectivos:**

1. Autoridade oficial sobre depuração paramétrica — DEV19R12
2. Zero mutação em diagnóstico — DEV19R1
3. Classificação obrigatória de falhas — DEV19R2
4. Sugestões explicáveis — DEV19R3
5. Reproducibilidade — DEV19R4
6. Repair Plans preservam GDM — DEV19R5
7. PSG em todo diagnóstico — DEV19R6
8. Runtime-only I/O — DEV19R7
9. Zero dependência GH API — DEV19R8
10. Relatório em toda inconsistência — DEV19R9
11. Auditabilidade — DEV19R10
12. Rastreabilidade de recomendações — DEV19R11

---

## 2. Vision

**Visão:** Depuração paramétrica deixa de ser trial-and-error no canvas. Torna-se **diagnóstico declarativo** sobre GDM, PSG e evidências de execução — com planos de correção validados antes de qualquer mutação.

| Dimensão                   | Estado alvo                                             |
| -------------------------- | ------------------------------------------------------- |
| **GDM-native**             | Failures localized to GDM ids — not component nicknames |
| **PSG-informed**           | Semantic failures use PSG — DEV19R6                     |
| **Read-only diagnosis**    | No definition mutation — DEV19R1                        |
| **Classified**             | Every failure typed — DEV19R2                           |
| **Explainable**            | Every suggestion traceable — DEV19R3                    |
| **Reproducible**           | Same failure context → same diagnostic — DEV19R4        |
| **GDM-preserving repairs** | Repair Plan maintains schema — DEV19R5                  |
| **Platform independent**   | No GH types — DEV19R8                                   |

---

## 3. Development Principles

### 3.1 Debug qualities (DEV19P1–10)

| ID           | Princípio                                      |
| ------------ | ---------------------------------------------- |
| **DEV19P1**  | **Non-mutating diagnosis** — DEV19R1           |
| **DEV19P2**  | **Classified failures** — DEV19R2              |
| **DEV19P3**  | **Explainable suggestions** — DEV19R3          |
| **DEV19P4**  | **Reproducible** — DEV19R4                     |
| **DEV19P5**  | **GDM-preserving repairs** — DEV19R5           |
| **DEV19P6**  | **PSG-required** — DEV19R6                     |
| **DEV19P7**  | **Runtime mediated** — DEV19R7                 |
| **DEV19P8**  | **Platform independent** — DEV19R8             |
| **DEV19P9**  | **Report on inconsistency** — DEV19R9          |
| **DEV19P10** | **Auditable + traceable** — DEV19R10, DEV19R11 |

### 3.2 Inviolable rules (DEV19R1–12)

| ID           | Regra                                                                 |
| ------------ | --------------------------------------------------------------------- |
| **DEV19R1**  | **Nenhum diagnóstico modifica a definição**                           |
| **DEV19R2**  | **Toda falha possui classificação**                                   |
| **DEV19R3**  | **Toda sugestão é explicável**                                        |
| **DEV19R4**  | **Todo diagnóstico é reproduzível**                                   |
| **DEV19R5**  | **Toda correção proposta preserva GDM**                               |
| **DEV19R6**  | **Toda análise utiliza PSG**                                          |
| **DEV19R7**  | **Runtime coordena todas as operações**                               |
| **DEV19R8**  | **Nenhuma lógica depende da API GH**                                  |
| **DEV19R9**  | **Toda inconsistência gera relatório**                                |
| **DEV19R10** | **Toda execução é auditável**                                         |
| **DEV19R11** | **Toda recomendação é rastreável**                                    |
| **DEV19R12** | **Este documento é a autoridade oficial sobre depuração paramétrica** |

---

## 4. Repository Architecture

### 4.1 Code location

```
packages/grasshopper/
└── debug/                      # DEV19 authority
    ├── diagnostic/             # Diagnostic Engine — orchestrator
    ├── detection/              # Issue Detector
    ├── dependency/             # Dependency Inspector
    ├── execution/              # Execution Inspector — DEV12
    ├── constraints/            # Constraint Inspector — PCM
    ├── repair/                 # Repair Planner
    ├── suggestions/            # Suggestion Engine
    ├── validation/             # Validation Engine — repair plan gate
    ├── telemetry/              # Telemetry Collector
    ├── monitor/                # Debug Monitor
    ├── serialization/          # Report serializers
    └── pipelines/              # Official pipelines §15.1

apps/grasshopper-platform/
└── debugging/                  # DEV08 — UI bridge only — Runtime triggers
```

**Note:** Cognitive decision to apply repairs belongs to [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) + [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md). Debug Engine **diagnoses and plans** — does not replace reasoning policy or auto-apply.

### 4.2 Debug flow

```
Runtime receives DebugRequest
    → Detection Pipeline — Issue Detector
    → Classification Pipeline — failure taxonomy — DEV19R2
    → Localization Pipeline — GDM/PSG refs
    → Explanation Pipeline — DEV19R3
    → Repair Planning Pipeline — Repair Planner + Suggestion Engine — DEV19R5
    → Validation Pipeline — Repair Plan GDM check — DEV19R5
    → Reporting Pipeline — Diagnostic Report — DEV19R9
    → Audit Pipeline — DEV19R10
    → Runtime delivers DebugResult DTO
    → Core SDK (authorize) → optional Command Engine (apply)
```

### 4.3 Forbidden locations

- **No debug logic in** `apps/grasshopper-platform/debugging/` — UI bridge only — DEV08R1
- **No GH SDK in** `packages/grasshopper/debug/`
- **No direct Core SDK calls from** debug/ — DEV19R7
- **No canvas mutation in** debug/ — DEV19R1, DEV16 owns apply
- **No auto-apply Repair Plan** — Runtime authorization required

---

## 5. Package Architecture

### 5.1 Official components

| Component                | Responsibility                                           |
| ------------------------ | -------------------------------------------------------- |
| **Diagnostic Engine**    | Orchestrate debug pipelines — DEV19R7                    |
| **Issue Detector**       | Scan GDM + PSG for structural/semantic/compute anomalies |
| **Dependency Inspector** | Trace broken or circular dependencies                    |
| **Execution Inspector**  | Localize runtime failures — DEV12 alignment              |
| **Constraint Inspector** | PCM port/type/contract violations                        |
| **Repair Planner**       | Emit GDM-preserving correction plans — DEV19R5           |
| **Suggestion Engine**    | Rank and explain repair options — DEV19R3                |
| **Validation Engine**    | Validate Repair Plan against GDM schema — DEV19R5        |
| **Telemetry Collector**  | Ingest execution + observer failure signals              |
| **Debug Monitor**        | Progress, cancellation, metrics — DEV19R10               |

### 5.2 Output model (canonical)

| Output                 | Schema owner | Required                                        |
| ---------------------- | ------------ | ----------------------------------------------- |
| **Diagnostic Report**  | DEV19        | Yes — DEV19R9                                   |
| **Issue Catalog**      | DEV19        | Yes — DEV19R2                                   |
| **Localization Map**   | DEV19        | When issues found                               |
| **Explanation Bundle** | DEV19        | Yes — DEV19R3                                   |
| **Repair Plan**        | DEV19        | When repair scope requested — **proposed only** |
| **Validation Report**  | DEV19        | When Repair Plan emitted                        |
| **Debug Audit**        | DEV19        | Yes — DEV19R10                                  |
| **PSG refs used**      | DEV10        | Yes — DEV19R6                                   |

### 5.3 Failure classification taxonomy — DEV19R2

| Class             | Examples                                         |
| ----------------- | ------------------------------------------------ |
| **Structural**    | Invalid wiring, orphan nodes, schema violation   |
| **Semantic**      | PSG operation mismatch, intent drift             |
| **Computational** | Execution failure, type coercion error           |
| **Constraint**    | PCM port incompatibility, missing required input |
| **Dependency**    | Circular reference, unresolved upstream          |
| **Context**       | Stale context ref, missing session binding       |

Every issue **must** map to exactly one primary class + optional secondary tags.

### 5.4 Explainability model — DEV19R3

Every suggestion includes:

| Field                    | Description                                                 |
| ------------------------ | ----------------------------------------------------------- |
| **Issue ID**             | Stable issue identifier                                     |
| **Classification**       | Primary failure class — DEV19R2                             |
| **Evidence refs**        | GDM node/edge ids, PSG operation refs, execution trace refs |
| **Root cause narrative** | Human-readable explanation                                  |
| **Repair action**        | Proposed GDM patch description — **not applied** — DEV19R1  |
| **Confidence**           | Ranked by Suggestion Engine                                 |
| **Trace refs**           | Recommendation lineage — DEV19R11                           |

---

## 6. Application Architecture

### 6.1 Failure → Knowledge pipeline

```
DebugRequest (from Runtime)
    → Intake — bind GDM, PSG — DEV19R6
    → Telemetry Collector — execution/observer signals
    → Detection Pipeline — Issue Detector
    → Classification Pipeline — DEV19R2
    → Localization Pipeline — GDM + PSG refs
    → Explanation Pipeline — DEV19R3
    → Repair Planning Pipeline (optional)
        → Dependency Inspector + Constraint Inspector + Execution Inspector
        → Repair Planner — GDM-preserving patch — DEV19R5
        → Suggestion Engine — ranked options — DEV19R3
        → Validation Engine — plan gate
    → Reporting Pipeline — Diagnostic Report — DEV19R9
    → Debug Monitor → Runtime progress events
    → Audit Pipeline — DEV19R10
```

### 6.2 Post-debug dispatch

| Outcome                     | Consumer                                                         |
| --------------------------- | ---------------------------------------------------------------- |
| **Diagnostic Report**       | Runtime → Core SDK Reasoning/Memory                              |
| **Repair Plan (validated)** | Runtime → Core SDK authorization → optional Command Engine DEV16 |
| **Issue overlay**           | Runtime → Platform UI — DEV08 `debugging/`                       |
| **Re-debug**                | Runtime → new DebugRequest with revised scope                    |

Debug Engine **never** calls Command Engine directly — DEV19R7. **Never** mutates GDM — DEV19R1.

### 6.3 Reproducibility — DEV19R4

Deterministic diagnosis requires:

- Immutable **GDM** input version ref
- Immutable **PSG** input version ref
- Stable **failure context** snapshot (execution error, lifecycle state)
- Versioned **detector registry** snapshot
- Immutable **telemetry** bundle at debug time
- Detector **configuration hash** in Debug Audit

---

## 7. SDK Architecture

**DEV19R7:** Debug Engine communicates **only via Runtime**.

| Direction                     | Allowed                           |
| ----------------------------- | --------------------------------- |
| Runtime → Debug Engine        | DebugRequest, context refs        |
| Debug Engine → Runtime        | DebugResult, reports, Repair Plan |
| Debug Engine → Core SDK       | **No** direct                     |
| Debug Engine → GH API         | **No** — DEV19R8                  |
| Debug Engine → Command Engine | **No** — Runtime routes apply     |

DTOs published in `sdk/` — `PeAiStudio.Parametric.Debug.*`.

---

## 8. Runtime Architecture

### 8.1 Runtime Debug API

| Runtime (DEV03)                        | Debug Engine (DEV19)          |
| -------------------------------------- | ----------------------------- |
| Debug Service facade                   | Orchestrates pipelines        |
| Session + definition scope             | Binds failure context         |
| Delivers Repair Plan to Command Engine | Post-authorization apply path |
| Progress events                        | Debug Monitor                 |

### 8.2 Integration with GHIE

| GHIE (behavior)               | DEV19 (implementation)                     |
| ----------------------------- | ------------------------------------------ |
| Failure interpretation policy | Explanation Bundle format                  |
| Repair authorization gate     | Runtime L5 token before DEV16 apply        |
| Root-cause reasoning          | Consumes Diagnostic Report — not in-engine |
| Safe repair policy            | Validation Engine + DEV19R5                |

### 8.3 Distinction from Analysis Engine (DEV18)

| DEV18 Analysis                           | DEV19 Debug                                 |
| ---------------------------------------- | ------------------------------------------- |
| Quality, complexity, performance metrics | **Failure detection and repair**            |
| Optimization Suggestions (general)       | **Repair Plan** (GDM-preserving, validated) |
| Quality Score                            | Issue Catalog + Classification              |
| Proactive evaluation                     | Reactive + continuous on failure signals    |
| Both read-only                           | Both read-only — DEV19R1                    |

---

## 9. State Management

### 9.1 Debug job states

```
Requested → Detecting → Classifying → Explaining → Planning → Validating → Succeeded
                                                      ↘ Failed → Audit + partial report
                                                      ↘ Canceled
```

### 9.2 Report versioning

| Artifact              | Versioning                                    |
| --------------------- | --------------------------------------------- |
| **Diagnostic Report** | debug_id + GDM version + PSG version          |
| **Repair Plan**       | Immutable once validated — linked to debug_id |
| **Issue Catalog**     | Snapshot at detection time                    |
| **Debug Audit**       | Append-only — DEV19R10                        |

---

## 10. Dependency Rules

### 10.1 DebugRequest model (canonical)

| Field                 | Required                                        |
| --------------------- | ----------------------------------------------- |
| **Request ID**        | Yes                                             |
| **Session ID**        | Yes                                             |
| **Project ID**        | When bound                                      |
| **Definition ID**     | Yes                                             |
| **Timestamp**         | Yes                                             |
| **Debug Scope**       | detect \| explain \| repair \| full             |
| **GDM ref**           | Yes                                             |
| **PSG ref**           | Yes — DEV19R6                                   |
| **Failure context**   | Error refs, lifecycle state, execution snapshot |
| **Telemetry refs**    | Observer/execution failure signals              |
| **Context refs**      | DEV15 Parametric Context                        |
| **Trace correlation** | DEV19R11                                        |

### 10.2 Dependency matrix

| From                   | To                    | Allowed                                      |
| ---------------------- | --------------------- | -------------------------------------------- |
| debug/                 | definition/ GDM types | Yes — read-only + Repair Plan emit — DEV19R5 |
| debug/                 | psg/ traversals       | Yes — read-only — DEV19R6                    |
| debug/                 | pcm/ registry         | Yes — read-only                              |
| debug/                 | execution/ metrics    | Yes — read-only — DEV12                      |
| debug/                 | analysis/ reports     | Yes — read-only — quality baseline           |
| debug/                 | Runtime API           | Yes — DEV19R7                                |
| debug/                 | Core SDK              | **No**                                       |
| debug/                 | GH SDK                | **No** — DEV19R8                             |
| debug/                 | command-engine/       | **No**                                       |
| platform debugging/ UI | debug/ package        | **No** direct — Runtime only                 |

---

## 11. Coding Standards

| Standard             | Rule                                                  |
| -------------------- | ----------------------------------------------------- |
| **Namespace**        | `PeAiStudio.Grasshopper.Debug.<area>`                 |
| **Pure diagnosis**   | Detectors return issues — no side effects — DEV19R1   |
| **GDM repair plans** | Repair Planner outputs valid GDM diff — DEV19R5       |
| **PSG traverse**     | Follow DEV10 graph — DEV19R6                          |
| **Classification**   | Every issue tagged — DEV19R2                          |
| **Errors**           | Diagnostic Report partial + Debug Audit               |
| **Logging**          | `request_id`, `debug_id`, `definition_id`, `issue_id` |
| **Tests**            | Golden failure fixtures → report snapshots — no GH    |

---

## 12. Testing Strategy

**Location:** `tests/grasshopper/debug/`.

| Test type               | Scope                                                  |
| ----------------------- | ------------------------------------------------------ |
| **Unit**                | Detector, inspector, repair planner, suggestion engine |
| **Contract**            | DEV19R1–R12 compliance                                 |
| **Read-only**           | No GDM mutation after debug — DEV19R1                  |
| **Classification**      | Every issue has class — DEV19R2                        |
| **Explainability**      | Every suggestion has rationale — DEV19R3               |
| **Reproducibility**     | Same input → same diagnostic — DEV19R4                 |
| **Repair GDM validity** | Repair Plan passes DEV09 schema — DEV19R5              |
| **PSG required**        | Reject missing PSG — DEV19R6                           |
| **Integration**         | Mock Runtime → DebugResult → mock Command Engine       |
| **Golden fixtures**     | Failure GDM+PSG → expected diagnostic snapshots        |

---

## 13. Build Pipeline

- Built as part of `packages/grasshopper/debug/`
- **Debug Manifest** in CI
- **Golden debug fixtures** regression suite
- Repair Plan validation on every CI debug test

---

## 14. Release Strategy

- Debug schema version in Debug Manifest
- New Issue Detector → minor version
- Breaking report shape → major
- Classification taxonomy changes → compatibility matrix update — DEV19R2

---

## 15. Rules

### 15.1 Official pipelines

| Pipeline                     | Purpose                                      |
| ---------------------------- | -------------------------------------------- |
| **Detection Pipeline**       | Issue Detector — scan GDM + PSG              |
| **Classification Pipeline**  | Failure taxonomy — DEV19R2                   |
| **Localization Pipeline**    | GDM/PSG/execution refs                       |
| **Explanation Pipeline**     | Narratives — DEV19R3                         |
| **Repair Planning Pipeline** | Repair Planner + Suggestion Engine — DEV19R5 |
| **Validation Pipeline**      | Repair Plan GDM gate — DEV19R5               |
| **Reporting Pipeline**       | Diagnostic Report — DEV19R9                  |
| **Audit Pipeline**           | Debug Audit — DEV19R10, DEV19R11             |

### 15.2 Public API

| API                 | Purpose                                    |
| ------------------- | ------------------------------------------ |
| **Debug API**       | Start, cancel, status — Runtime bridge     |
| **Report API**      | Retrieve Diagnostic Report, Issue Catalog  |
| **Repair API**      | Retrieve validated Repair Plan — read-only |
| **Suggestion API**  | Ranked repair options — DEV19R3            |
| **Diagnostics API** | Timeline, monitor metrics                  |

---

## 16. Constraints

| Constraint                 | Descrição                                  |
| -------------------------- | ------------------------------------------ |
| **Non-mutating**           | DEV19R1 — diagnosis never modifies GDM     |
| **PSG required**           | DEV19R6                                    |
| **GDM-preserving repairs** | DEV19R5                                    |
| **Classified failures**    | DEV19R2                                    |
| **Report mandatory**       | DEV19R9                                    |
| **Runtime only**           | DEV19R7                                    |
| **No GH API**              | DEV19R8                                    |
| **GHIE alignment**         | Behavior spec — not duplicated logic in UI |

---

## 17. Anti-Patterns

| Anti-pattern                       | Violation         | Correctivo                           |
| ---------------------------------- | ----------------- | ------------------------------------ |
| **Auto-apply Repair Plan**         | DEV19R1, DEV16    | Runtime → cognition → Command Engine |
| **Debug native `.gh` directly**    | DEV19R8           | GDM via DEV09                        |
| **Skip PSG on debug**              | DEV19R6           | PSG bind at intake                   |
| **Unclassified issue**             | DEV19R2           | Classification Pipeline              |
| **Silent debug failure**           | DEV19R9, DEV19R10 | Debug Audit + partial report         |
| **Repair Plan breaks GDM**         | DEV19R5           | Validation Engine                    |
| **GH component GUID in issue ref** | DEV19R8           | GDM node id + PCM Type               |
| **Debug logic in platform UI**     | DEV08R1           | packages/grasshopper/debug/          |
| **Direct Core SDK call**           | DEV19R7           | Runtime API                          |
| **Confuse debug with analysis**    | DEV18/DEV19       | Analysis = quality; Debug = failures |
| **Mutate GDM in detector**         | DEV19R1           | Return issues only                   |
| **Non-explainable suggestion**     | DEV19R3           | Explanation Bundle                   |

---

## 18. Future Evolution

| Horizon                          | Capability                                                      |
| -------------------------------- | --------------------------------------------------------------- |
| **Continuous debug**             | Observer failure stream → incremental re-detection              |
| **Cross-VPL debug**              | Same GDM diagnostic — platform adapters                         |
| **Collaborative repair review**  | Shared Repair Plan annotations                                  |
| **Learning from applied fixes**  | Command Engine outcomes → suggestion ranking — not in-engine ML |
| **Predictive failure detection** | Analysis + Debug correlation — DEV18 baseline                   |

**Frozen:** DEV19R1–12, components §5.1, pipelines §15.1, GDE Graph schema, classification taxonomy §5.3.

---

## 19. Integration

### 19.1 Development stack

| Documento                                                                                                      | Integração                                         |
| -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md) DEV-02                                                       | Consumes diagnostics — authorizes repair — DEV19R8 |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md) DEV-03                                                         | Debug API — DEV19R7                                |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md) DEV-08                               | UI bridge — `debugging/`                           |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md) DEV-09                                         | GDM input + Repair Plan — DEV19R5                  |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md) DEV-10                     | PSG input — DEV19R6                                |
| [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md) DEV-11       | Failed state trigger                               |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) DEV-12                 | Execution Inspector                                |
| [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md) DEV-13                   | Constraint Inspector                               |
| [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md) DEV-14                               | Failure telemetry                                  |
| [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) DEV-15 | Context in reports                                 |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) DEV-16                   | Apply Repair Plan — post-auth                      |
| [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md) DEV-17             | Upstream defect source                             |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) DEV-18                 | Quality baseline                                   |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) GHIE                               | Behavior authority                                 |
| [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md) CA-04                                      | Repair authorization                               |

### 19.2 Ownership matrix

| Topic                         | Owner                               |
| ----------------------------- | ----------------------------------- |
| **Grasshopper Debug Engine**  | **DEV19 (this doc)**                |
| **GDE Graph schema**          | **DEV19** (`GDE_*`)                 |
| **GDM input + repair schema** | DEV09 + DEV19 Repair Planner        |
| **PSG input schema**          | DEV10                               |
| **Failure classification**    | **DEV19**                           |
| **Canvas apply**              | DEV16 — **never direct from DEV19** |
| **Cognitive behavior**        | GHIE + DEV02                        |
| **Platform UI bridge**        | DEV08 `debugging/`                  |
| **Orchestration**             | DEV03 Runtime                       |

### 19.3 Parametric stack summary

| Layer         | DEV              |
| ------------- | ---------------- |
| Platform      | DEV08            |
| Perception    | DEV14            |
| Context       | DEV15            |
| Synthesis     | DEV17 Generation |
| Evaluation    | DEV18 Analysis   |
| **Diagnosis** | **DEV19 Debug**  |
| Actuation     | DEV16            |
| Components    | DEV13 PCM        |
| Structure     | DEV09 GDM        |
| Semantics     | DEV10 PSG        |
| Lifecycle     | DEV11            |
| Execution     | DEV12            |

---

## 20. Epilogue

Depuração paramétrica inteligente não é adivinhar qual componente falhou. É **diagnóstico disciplinado** — falhas classificadas, localizadas em GDM e PSG, explicadas em linguagem operacional, correções propostas como planos GDM válidos **antes** de qualquer fio ser alterado no canvas.

O [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md) define **como** a IA deve interpretar falhas e autorizar reparos. O **Debug Engine** **detecta, explica e planeia**. O [Analysis Engine](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) **avalia qualidade global**. O [Command Engine](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md) **aplica** apenas o que foi validado e autorizado.

Sem DEV19, falhas permanecem opacas no canvas. Com DEV19, tornam-se **conhecimento acionável** — classificado, explicável, reproduzível, auditável, independente da plataforma.

> _"O Grasshopper Debug Engine constitui o sistema oficial de diagnóstico do PE AI Studio, transformando inconsistências estruturais, semânticas e computacionais em conhecimento explicável e planos de correção, preservando a separação entre diagnóstico, execução e cognição."_

---

## Document History

| Version | Date       | Author                   | Changes                                                         |
| ------- | ---------- | ------------------------ | --------------------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Grasshopper Debug Engine Architecture — DEV19-PEAI-2026 |

## Related Documents

| Document                                                                                | Relationship               |
| --------------------------------------------------------------------------------------- | -------------------------- |
| [Development Index](README.md)                                                          | Navigation                 |
| [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)               | UI bridge — DEV08          |
| [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                         | GDM input + repair — DEV09 |
| [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)     | PSG input — DEV10          |
| [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md) | Execution failures — DEV12 |
| [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md) | Quality baseline — DEV18   |
| [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)   | Apply Repair Plan — DEV16  |
| [Grasshopper Intelligence Engine](../ai/GRASSHOPPER_INTELLIGENCE_ENGINE.md)             | Cognitive behavior — GHIE  |
| [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                         | Orchestration — DEV03      |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                      | tests/grasshopper/debug/   |

## Debug Pipeline

```
Failure → Detect → Classify → Localize → Explain → Repair Plan → Validate → Runtime → Authorize → Apply (DEV16)
```
