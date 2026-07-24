# Architecture Baseline & Governance Architecture

## Architecture Baseline — Referência Normativa Oficial v1.0

| Field                   | Value                                                                                                                       |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**         | DEV30-PEAI-2026                                                                                                             |
| **Version**             | 1.0                                                                                                                         |
| **Status**              | **Active — Maximum Architecture Baseline Authority**                                                                        |
| **Owner**               | Chief Software Architect · Chief AI Architect                                                                               |
| **Co-owners**           | CTO · Chief Product Architect                                                                                               |
| **Issued under**        | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                         |
| **Parent authority**    | [Governance](../GOVERNANCE.md) · [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                        |
| **Baseline scope**      | CA-01 → CA-06 · DEV-01 → DEV-30                                                                                             |
| **Execution alignment** | [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV01 · [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)          |
| **Last Reviewed**       | 2026-07-23                                                                                                                  |
| **Horizon**             | Permanent — evolves via ADR + versioned amendment only                                                                      |
| **Nature**              | **Architecture baseline layer** — contracts, dependencies, conformance, evolution — no runtime execution · no product logic |

**Autoridade:** Este documento estabelece **oficialmente a Baseline Arquitetural v1.0** do PE AI Studio — referência normativa que consolida documentos, contratos públicos, dependências, regras de evolução e critérios de conformidade.

**Distinção inviolável:**

| Documento                                                           | Pergunta                                 | Escopo                                       |
| ------------------------------------------------------------------- | ---------------------------------------- | -------------------------------------------- |
| **Architecture Baseline (este doc)**                                | _Qual é a referência normativa oficial?_ | Contracts, dependencies, conformance — DEV30 |
| [Governance](../GOVERNANCE.md)                                      | _Como documentos se hierarquizam?_       | Documentation hierarchy                      |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                   | _Como o código é organizado?_            | Repository structure — DEV01                 |
| [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                   | _Onde vivem os serviços cognitivos?_     | SDK contracts — DEV02                        |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md) | _Como o sistema pensa?_                  | Cognitive layers — CA-01                     |

**Regras de isolamento:**

- Baseline **NÃO implementa** runtime — DEV03
- Baseline **NÃO interpreta** intenções — DEV20
- Baseline **NÃO executa** Tasks — DEV22
- **Única** responsabilidade: **referência normativa, governança e conformidade arquitetural** — DEV30R11
- Nenhum documento posterior pode **contradizer** esta Baseline sem atualização formal — DEV30R3
- Toda arquitetura futura (DEV-31+) deve **declarar compatibilidade** — DEV30R12

---

## Princípio Fundamental

A Architecture Baseline constitui a **referência normativa oficial** do PE AI Studio.

Consolida **documentos independentes integrados por contratos explícitos**, garantindo estabilidade, consistência, compatibilidade evolutiva e governança técnica.

A arquitetura é composta por documentos independentes, porém integrados por contratos explícitos.  
**A Baseline define esses contratos.**

---

## Princípio Arquitetural Oficial

> _"A Architecture Baseline & Governance Architecture estabelece a referência normativa oficial do PE AI Studio, consolidando contratos, dependências, critérios de conformidade e regras de evolução, garantindo estabilidade, auditabilidade, compatibilidade e governança de toda a arquitetura da plataforma."_

---

## Official Artifacts

| Artefacto                  | Definição                                                                                           |
| -------------------------- | --------------------------------------------------------------------------------------------------- |
| **Architecture Baseline**  | Consolidated v1.0 scope — CA-01→06 · DEV-01→30                                                      |
| **Dependency Matrix**      | Explicit document dependencies — DEV30R2                                                            |
| **Contract Registry**      | Public API contracts per layer                                                                      |
| **Architecture Inventory** | Full document catalog with Document IDs                                                             |
| **Compatibility Report**   | DEV-31+ compatibility declarations — DEV30R12                                                       |
| **Conformance Report**     | Compliance criteria evaluation — [CONFORMANCE_REPORT.md](../../releases/v1.0/CONFORMANCE_REPORT.md) |
| **Audit Report**           | Audit checklist results — §10                                                                       |
| **Evolution Registry**     | Controlled and incompatible change log — DEV30R6                                                    |

---

## Official Baseline Graph

O **Baseline Graph (BLG Graph)** — node type `BLG_*`:

```
Executive Directive 001
    ↓
Governance (docs/GOVERNANCE.md)
    ↓
Architecture Baseline (DEV30)
    ↓
├── Cognitive Architecture (CA-01 → CA-06)
└── Development Architecture (DEV-01 → DEV-29)
    ↓
Contract Registry · Dependency Matrix
    ↓
Monorepo · Runtime · Packages · Tests
    ↓
Engineering Governance (ENG01)
```

---

## Platform Stack Position

| Layer                        | Authority           | Baseline role                               |
| ---------------------------- | ------------------- | ------------------------------------------- |
| **Executive Directive 001**  | CTO                 | Authorization source                        |
| **Governance**               | Chief Architect     | Documentation hierarchy                     |
| **Architecture Baseline**    | **DEV30**           | **Normative reference** — DEV30R11          |
| **Architecture Release 1.0** | **AR01**            | **Frozen stable release**                   |
| **Engineering Governance**   | **ENG01**           | **Implementation authority** — extends AR01 |
| Cognitive Architecture       | CA-01→06            | System thinking contracts                   |
| Development Architecture     | DEV-01→30           | Code organization contracts                 |
| Implementation               | Monorepo · packages | Baseline + engineering conformance          |

---

## 1. Mission

Estabelecer a **referência oficial** da arquitetura do PE AI Studio, garantindo **estabilidade**, **consistência**, **compatibilidade evolutiva** e **governança técnica**.

**Objectivos:**

1. Baseline normativa oficial — DEV30R11
2. Inventário completo CA-01→06 · DEV-01→29 — DEV30R1
3. Dependências explícitas — DEV30R2
4. Governança sincronizada em mudanças — DEV30R3
5. Contratos públicos protegidos — DEV30R4
6. Independência de plataforma — DEV30R5
7. Rastreabilidade de evolução — DEV30R6
8. Versionamento documental — DEV30R7
9. Auditabilidade — DEV30R8
10. Reproducibilidade — DEV30R9
11. Extensões conformes — DEV30R10
12. Compatibilidade futura declarada — DEV30R12

---

## 2. Vision

**Visão:** A arquitetura é composta por documentos independentes, porém integrados por contratos explícitos. A Baseline define esses contratos.

| Dimensão                   | Estado alvo                                       |
| -------------------------- | ------------------------------------------------- |
| **Architecture First**     | Every decision traceable to baseline — DEV30R11   |
| **Single Source of Truth** | One normative reference — DEV30R1                 |
| **Contract Driven**        | Integration via public contracts — DEV30R4        |
| **Backward Compatible**    | Controlled evolution — §8                         |
| **Version Controlled**     | Every document versioned — DEV30R7                |
| **Deterministic**          | Same baseline → same conformance criteria         |
| **Auditable**              | Audit checklist — DEV30R8                         |
| **Governed**               | Governance sync on change — DEV30R3               |
| **Platform Independent**   | Contracts platform-agnostic — DEV30R5             |
| **Extensible**             | DEV-31+ with compatibility declaration — DEV30R12 |

---

## 3. Development Principles

### 3.1 Baseline qualities (DEV30P1–10)

| ID           | Princípio                            |
| ------------ | ------------------------------------ |
| **DEV30P1**  | **Architecture First** — DEV30R11    |
| **DEV30P2**  | **Single Source of Truth** — DEV30R1 |
| **DEV30P3**  | **Contract Driven** — DEV30R4        |
| **DEV30P4**  | **Backward Compatible**              | Evolution policy §8     |
| **DEV30P5**  | **Version Controlled** — DEV30R7     |
| **DEV30P6**  | **Deterministic**                    | Conformance criteria §9 |
| **DEV30P7**  | **Auditable** — DEV30R8              |
| **DEV30P8**  | **Governed** — DEV30R3               |
| **DEV30P9**  | **Platform Independent** — DEV30R5   |
| **DEV30P10** | **Extensible** — DEV30R10, DEV30R12  |

### 3.2 Inviolable rules (DEV30R1–12)

| ID           | Regra                                                                                                          |
| ------------ | -------------------------------------------------------------------------------------------------------------- |
| **DEV30R1**  | **Todo documento arquitetural pertence à Baseline oficial**                                                    |
| **DEV30R2**  | **Toda dependência entre documentos é explícita**                                                              |
| **DEV30R3**  | **Toda mudança arquitetural requer atualização da governança**                                                 |
| **DEV30R4**  | **Nenhum contrato público pode ser alterado sem revisão arquitetural**                                         |
| **DEV30R5**  | **Toda arquitetura deve permanecer independente de plataforma**                                                |
| **DEV30R6**  | **Toda evolução preserva rastreabilidade**                                                                     |
| **DEV30R7**  | **Toda documentação possui versionamento**                                                                     |
| **DEV30R8**  | **Toda arquitetura é auditável**                                                                               |
| **DEV30R9**  | **Toda arquitetura é reproduzível**                                                                            |
| **DEV30R10** | **Toda extensão deve respeitar esta Baseline**                                                                 |
| **DEV30R11** | **Esta Baseline constitui a referência normativa oficial do PE AI Studio**                                     |
| **DEV30R12** | **Qualquer futura arquitetura (DEV-31+) deverá declarar explicitamente sua compatibilidade com esta Baseline** |

---

## 4. Repository Architecture

### 4.1 Code and tooling location

```
docs/
├── GOVERNANCE.md                   # Documentation hierarchy — sync with DEV30
├── DOCUMENTATION_MANIFEST.yaml     # Gate manifest — DEV30R1 inventory
└── development/
    └── ARCHITECTURE_BASELINE_GOVERNANCE.md  # DEV30 authority (this doc)

tools/
└── architecture-baseline/          # DEV30 authority — audit tooling
    ├── registry/                   # Architecture Registry
    ├── contracts/                  # Contract Registry
    ├── dependencies/               # Dependency Matrix validator
    ├── conformance/                # Conformance checker
    └── audit/                      # Audit Report generator

tests/
└── governance/
    └── architecture-baseline/      # DEV30R compliance tests
```

**Note:** Baseline **never** contains product runtime logic — DEV03. Baseline **validates** documentation and contract conformance.

### 4.2 Baseline validation flow

```
Documentation change proposed
    → Governance update check — DEV30R3
    → Dependency Matrix validation — DEV30R2
    → Contract Registry diff — DEV30R4
    → Conformance criteria check — §9
    → Audit checklist — §10
    → Compatibility Report (if DEV-31+) — DEV30R12
    → Evolution Registry entry — DEV30R6
    → Audit Report published — DEV30R8
```

### 4.3 Forbidden locations

- **No architectural rules in** apps/ without DEV document
- **No circular dependencies** in Dependency Matrix — DEV30R2
- **No internal module coupling** across package boundaries
- **No contract change** without ADR + baseline update — DEV30R4
- **No DEV-31+ document** without compatibility declaration — DEV30R12

---

## 5. Package Architecture

### 5.1 Official components

| Component                      | Responsibility                           |
| ------------------------------ | ---------------------------------------- |
| **Architecture Registry**      | Catalog all baseline documents — DEV30R1 |
| **Contract Registry**          | Public API contracts per layer — DEV30R4 |
| **Dependency Matrix Manager**  | Explicit dependencies — DEV30R2          |
| **Conformance Validator**      | §9 criteria enforcement                  |
| **Audit Manager**              | §10 checklist execution — DEV30R8        |
| **Evolution Registry Manager** | Change log — DEV30R6                     |
| **Compatibility Checker**      | DEV-31+ declarations — DEV30R12          |
| **Governance Sync Validator**  | GOVERNANCE.md alignment — DEV30R3        |

### 5.2 Baseline states (canonical)

| State              | Description                          |
| ------------------ | ------------------------------------ |
| **Draft**          | Proposed baseline amendment          |
| **Active**         | Current normative reference — v1.0   |
| **Deprecated**     | Superseded — retained for audit      |
| **Frozen**         | No changes without ADR               |
| **Audited**        | Last audit passed — DEV30R8          |
| **Non-Conformant** | Audit failure — remediation required |

### 5.3 Canonical models

| Model                               | Schema owner | Required                  |
| ----------------------------------- | ------------ | ------------------------- |
| **Architecture Baseline Model**     | DEV30        | v1.0 scope definition     |
| **Dependency Matrix Model**         | DEV30        | Explicit edges — DEV30R2  |
| **Contract Registry Model**         | DEV30        | Public API refs — DEV30R4 |
| **Architecture Inventory Model**    | DEV30        | Document ID catalog       |
| **Conformance Report Model**        | DEV30        | §9 evaluation             |
| **Audit Report Model**              | DEV30        | §10 results               |
| **Evolution Registry Model**        | DEV30        | Change lineage — DEV30R6  |
| **Compatibility Declaration Model** | DEV30        | DEV-31+ — DEV30R12        |

---

## 6. Baseline Scope — Cognitive Architecture (CA-01 → CA-06)

| ID        | Document                                                                                            | Path                 | Document ID    |
| --------- | --------------------------------------------------------------------------------------------------- | -------------------- | -------------- |
| **CA-01** | [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)                                 | `docs/architecture/` | CA-PEAI-2026   |
| **CA-02** | [Knowledge Graph Architecture](../architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md)                     | `docs/architecture/` | KGA-PEAI-2026  |
| **CA-03** | [Memory Architecture](../architecture/MEMORY_ARCHITECTURE.md)                                       | `docs/architecture/` | MA-PEAI-2026   |
| **CA-04** | [Reasoning Architecture](../architecture/REASONING_ARCHITECTURE.md)                                 | `docs/architecture/` | RA-PEAI-2026   |
| **CA-05** | [Multi-Agent Orchestration Architecture](../architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md) | `docs/architecture/` | MAOA-PEAI-2026 |
| **CA-06** | [PE AI Studio Operating System](../architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md)                   | `docs/architecture/` | PAOS-PEAI-2026 |

---

## 7. Baseline Scope — Development Architecture (DEV-01 → DEV-30)

| ID         | Document                                                                                                | Path                | Document ID     |
| ---------- | ------------------------------------------------------------------------------------------------------- | ------------------- | --------------- |
| **DEV-01** | [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                                                       | `docs/development/` | DEV01-PEAI-2026 |
| **DEV-02** | [Core SDK Architecture](CORE_SDK_ARCHITECTURE.md)                                                       | `docs/development/` | DEV02-PEAI-2026 |
| **DEV-03** | [Runtime Architecture](RUNTIME_ARCHITECTURE.md)                                                         | `docs/development/` | DEV03-PEAI-2026 |
| **DEV-04** | [Rhino Plugin Architecture](RHINO_PLUGIN_ARCHITECTURE.md)                                               | `docs/development/` | DEV04-PEAI-2026 |
| **DEV-05** | [Rhino Observer Architecture](RHINO_OBSERVER_ARCHITECTURE.md)                                           | `docs/development/` | DEV05-PEAI-2026 |
| **DEV-06** | [Rhino Command Engine Architecture](RHINO_COMMAND_ENGINE_ARCHITECTURE.md)                               | `docs/development/` | DEV06-PEAI-2026 |
| **DEV-07** | [Rhino Context Synchronization Architecture](RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md)             | `docs/development/` | DEV07-PEAI-2026 |
| **DEV-08** | [Grasshopper Platform Architecture](GRASSHOPPER_PLATFORM_ARCHITECTURE.md)                               | `docs/development/` | DEV08-PEAI-2026 |
| **DEV-09** | [Grasshopper Definition Model](GRASSHOPPER_DEFINITION_MODEL.md)                                         | `docs/development/` | DEV09-PEAI-2026 |
| **DEV-10** | [Parametric Semantic Graph Architecture](PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md)                     | `docs/development/` | DEV10-PEAI-2026 |
| **DEV-11** | [Grasshopper Definition Lifecycle Architecture](GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md)       | `docs/development/` | DEV11-PEAI-2026 |
| **DEV-12** | [Grasshopper Execution Model Architecture](GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md)                 | `docs/development/` | DEV12-PEAI-2026 |
| **DEV-13** | [Parametric Component Model Architecture](PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md)                   | `docs/development/` | DEV13-PEAI-2026 |
| **DEV-14** | [Grasshopper Observer Architecture](GRASSHOPPER_OBSERVER_ARCHITECTURE.md)                               | `docs/development/` | DEV14-PEAI-2026 |
| **DEV-15** | [Grasshopper Context Synchronization Architecture](GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md) | `docs/development/` | DEV15-PEAI-2026 |
| **DEV-16** | [Grasshopper Command Engine Architecture](GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md)                   | `docs/development/` | DEV16-PEAI-2026 |
| **DEV-17** | [Grasshopper Generation Engine Architecture](GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md)             | `docs/development/` | DEV17-PEAI-2026 |
| **DEV-18** | [Grasshopper Analysis Engine Architecture](GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md)                 | `docs/development/` | DEV18-PEAI-2026 |
| **DEV-19** | [Grasshopper Debug Engine Architecture](GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md)                       | `docs/development/` | DEV19-PEAI-2026 |
| **DEV-20** | [Intent Orchestration Architecture](INTENT_ORCHESTRATION_ARCHITECTURE.md)                               | `docs/development/` | DEV20-PEAI-2026 |
| **DEV-21** | [Planning Architecture](PLANNING_ARCHITECTURE.md)                                                       | `docs/development/` | DEV21-PEAI-2026 |
| **DEV-22** | [Task Execution Architecture](TASK_EXECUTION_ARCHITECTURE.md)                                           | `docs/development/` | DEV22-PEAI-2026 |
| **DEV-23** | [Agent Coordination Architecture](AGENT_COORDINATION_ARCHITECTURE.md)                                   | `docs/development/` | DEV23-PEAI-2026 |
| **DEV-24** | [Tool Invocation Architecture](TOOL_INVOCATION_ARCHITECTURE.md)                                         | `docs/development/` | DEV24-PEAI-2026 |
| **DEV-25** | [Multi-Agent Collaboration Architecture](MULTI_AGENT_COLLABORATION_ARCHITECTURE.md)                     | `docs/development/` | DEV25-PEAI-2026 |
| **DEV-26** | [Workflow Architecture](WORKFLOW_ARCHITECTURE.md)                                                       | `docs/development/` | DEV26-PEAI-2026 |
| **DEV-27** | [Session Architecture](SESSION_ARCHITECTURE.md)                                                         | `docs/development/` | DEV27-PEAI-2026 |
| **DEV-28** | [Conversation Architecture](CONVERSATION_ARCHITECTURE.md)                                               | `docs/development/` | DEV28-PEAI-2026 |
| **DEV-29** | [Human Interaction Architecture](HUMAN_INTERACTION_ARCHITECTURE.md)                                     | `docs/development/` | DEV29-PEAI-2026 |
| **DEV-30** | [Architecture Baseline & Governance](ARCHITECTURE_BASELINE_GOVERNANCE.md)                               | `docs/development/` | DEV30-PEAI-2026 |

**Baseline v1.0 total:** 6 Cognitive + 30 Development = **36 normative documents**.

---

## 8. Official Contracts

| Contract                      | Owner    | Public API ref                             |
| ----------------------------- | -------- | ------------------------------------------ |
| **Core SDK**                  | DEV02    | `PeAiStudio.Core.*`                        |
| **Runtime**                   | DEV03    | Runtime host API                           |
| **Rhino Platform**            | DEV04–07 | Plugin · Observer · Command · Context Sync |
| **Grasshopper Platform**      | DEV08–19 | Platform · GDM · PSG · PCM · Engines       |
| **Intent**                    | DEV20    | Execution Plan contract                    |
| **Workflow**                  | DEV26    | Workflow Graph contract                    |
| **Planning**                  | DEV21    | Execution Graph contract                   |
| **Agent Coordination**        | DEV23    | Agent assignment contract                  |
| **Task Execution**            | DEV22    | Task dispatch contract                     |
| **Tool Invocation**           | DEV24    | Tool call contract                         |
| **Multi-Agent Collaboration** | DEV25    | Collaboration protocol contract            |
| **Session**                   | DEV27    | Session lifecycle contract                 |
| **Conversation**              | DEV28    | Message · timeline contract                |
| **Human Interaction**         | DEV29    | Input/output · channel contract            |
| **Architecture Baseline**     | DEV30    | Baseline · governance contract             |
| **Memory**                    | CA-03    | Memory type contract                       |
| **Knowledge**                 | CA-02    | USG · graph contract                       |
| **Cognition**                 | CA-01    | Cognitive layer contract                   |

Toda integração ocorre por **contratos públicos**. Nenhum módulo pode depender de **implementações internas** de outro módulo — DEV30R4.

---

## 9. Dependency Matrix

### 9.1 Cognitive pipeline (authoritative order)

```
Human User
    → DEV29 Human Interaction
    → DEV27 Session
    → DEV28 Conversation
    → DEV20 Intent Orchestration
    → DEV26 Workflow
    → DEV21 Planning
    → DEV23 Agent Coordination
    → DEV22 Task Execution
    → DEV25 Multi-Agent Collaboration
    → DEV24 Tool Invocation
    → DEV03 Runtime
    → DEV06 Rhino Command Engine · DEV16 GH Command Engine
    → DEV17–19 Parametric Engines
```

### 9.2 Dependency rules

| Rule                          | Description                             |
| ----------------------------- | --------------------------------------- |
| **Explicit only**             | Every edge documented — DEV30R2         |
| **No cycles**                 | Circular dependencies forbidden         |
| **Public contracts**          | Integration via published API — DEV30R4 |
| **No internal coupling**      | No cross-package internal imports       |
| **Downstream reads upstream** | Intent reads Conversation; not reverse  |
| **Runtime hosts all I/O**     | DEV03 boundary for cross-layer dispatch |

### 9.3 Platform symmetry

| Rhino (DEV04–07)     | Grasshopper (DEV08–19) | Contract        |
| -------------------- | ---------------------- | --------------- |
| Observer DEV05       | Observer DEV14         | Sensory events  |
| Context Sync DEV07   | Context Sync DEV15     | Context bridge  |
| Command Engine DEV06 | Command Engine DEV16   | Motor actuation |
| —                    | Generation DEV17       | Synthesis       |
| —                    | Analysis DEV18         | Evaluation      |
| —                    | Debug DEV19            | Diagnosis       |

---

## 10. Evolution Policy

### 10.1 Compatible changes (minor)

| Change type           | Example                        | Process                       |
| --------------------- | ------------------------------ | ----------------------------- |
| **New components**    | New manager in existing DEV    | Document update + cross-links |
| **New optional APIs** | Optional SDK method            | Minor version bump            |
| **New adapters**      | New channel adapter — DEV29R11 | Adapter registration          |
| **New agents**        | Agent type in DEV23            | DEV23 amendment               |
| **New platforms**     | Third native platform          | New DEV document + DEV30R12   |

### 10.2 Controlled changes (requires review)

| Change type       | Process                            |
| ----------------- | ---------------------------------- |
| **Deprecations**  | ADR + Evolution Registry — DEV30R6 |
| **Substitutions** | ADR + migration guide              |
| **Migrations**    | Compatibility Report + test suite  |

### 10.3 Incompatible changes (major — forbidden without ADR)

| Change type                    | Violation                  |
| ------------------------------ | -------------------------- |
| **Public contract alteration** | DEV30R4                    |
| **Official rule break**        | Frozen rules in source DEV |
| **Responsibility shift**       | Layer boundary violation   |

---

## 11. Conformance Criteria

Todo documento arquitetural na Baseline **deve possuir**:

| Criterion              | Required                   |
| ---------------------- | -------------------------- |
| **Document ID**        | Yes — e.g. DEV28-PEAI-2026 |
| **Mission**            | Yes                        |
| **Vision**             | Yes                        |
| **Principles**         | Yes — P* and R* rules      |
| **Architecture**       | Yes — graph or stack       |
| **Components**         | Yes                        |
| **Models**             | Yes                        |
| **Pipelines**          | Yes                        |
| **Artifacts**          | Yes                        |
| **Public API**         | Yes                        |
| **Rules**              | Yes — frozen R* set        |
| **Official Principle** | Yes — quoted statement     |
| **Objective**          | Yes — epilogue             |
| **Cross-links**        | Yes — upstream/downstream  |
| **Governance**         | Yes — GOVERNANCE + ED-001  |
| **Testing**            | Yes — test location        |

---

## 12. Audit Checklist

| #   | Check                                                   | DEV30R  |
| --- | ------------------------------------------------------- | ------- |
| 1   | **Integridade documental** — all 35 docs present        | DEV30R1 |
| 2   | **Cross-links válidos** — no broken references          | DEV30R2 |
| 3   | **Governança sincronizada** — GOVERNANCE.md current     | DEV30R3 |
| 4   | **Versionamento consistente** — Document History        | DEV30R7 |
| 5   | **Regras congeladas** — R* rules marked frozen          | DEV30R4 |
| 6   | **Dependências válidas** — Dependency Matrix acyclic    | DEV30R2 |
| 7   | **Ausência de ciclos** — graph validation               | DEV30R2 |
| 8   | **Contratos preservados** — Contract Registry match     | DEV30R4 |
| 9   | **Packages existentes** — monorepo paths match DEV docs | DEV30R9 |
| 10  | **Testes correspondentes** — test dirs per DEV §12      | DEV30R8 |

---

## 13. Testing Strategy

**Location:** `tests/governance/architecture-baseline/`.

| Test type             | Scope                                    |
| --------------------- | ---------------------------------------- |
| **Inventory**         | All CA + DEV docs in manifest — DEV30R1  |
| **Cross-link**        | Valid markdown links                     |
| **Dependency**        | Acyclic matrix — DEV30R2                 |
| **Conformance**       | §11 criteria per document                |
| **Governance sync**   | GOVERNANCE hierarchy match — DEV30R3     |
| **Contract registry** | Public API declarations — DEV30R4        |
| **Manifest gate**     | DOCUMENTATION_MANIFEST.yaml completeness |

---

## 14. Build Pipeline

- Baseline audit runs in CI via `tools/architecture-baseline/`
- **Architecture Baseline Manifest** generated on release
- **Conformance Report** published per sprint gate

---

## 15. Release Strategy

- Baseline version **1.0** frozen with DEV-01→29 + CA-01→06
- New DEV document → Baseline minor version + inventory update
- Contract break → Baseline major version + ADR
- DEV-31+ → Compatibility Declaration required — DEV30R12

---

## 16. Rules

### 16.1 Official pipelines

| Pipeline                           | Purpose                               |
| ---------------------------------- | ------------------------------------- |
| **Baseline Validation Pipeline**   | Full inventory check — DEV30R1        |
| **Dependency Validation Pipeline** | Matrix acyclic check — DEV30R2        |
| **Governance Sync Pipeline**       | GOVERNANCE alignment — DEV30R3        |
| **Contract Diff Pipeline**         | Public API change detection — DEV30R4 |
| **Conformance Pipeline**           | §11 criteria evaluation               |
| **Audit Pipeline**                 | §12 checklist — DEV30R8               |
| **Evolution Registry Pipeline**    | Change log — DEV30R6                  |
| **Compatibility Pipeline**         | DEV-31+ declarations — DEV30R12       |

### 16.2 Public API

| API                           | Purpose                                  |
| ----------------------------- | ---------------------------------------- |
| **Architecture Registry API** | Query baseline inventory — DEV30R1       |
| **Contract Registry API**     | Query public contracts — DEV30R4         |
| **Dependency API**            | Query Dependency Matrix — DEV30R2        |
| **Governance API**            | Hierarchy and amendment status — DEV30R3 |
| **Compliance API**            | Conformance evaluation — §11             |
| **Audit API**                 | Run audit checklist — §12                |

---

## 17. Constraints

| Constraint                | Descrição                        |
| ------------------------- | -------------------------------- |
| **Baseline authority**    | DEV30R11                         |
| **Explicit dependencies** | DEV30R2                          |
| **Governance on change**  | DEV30R3                          |
| **Protected contracts**   | DEV30R4                          |
| **Platform independent**  | DEV30R5                          |
| **Future compatibility**  | DEV30R12                         |
| **No contradictions**     | Without formal governance update |

---

## 18. Anti-Patterns

| Anti-pattern                       | Violation | Correctivo                |
| ---------------------------------- | --------- | ------------------------- |
| **Undocumented dependency**        | DEV30R2   | Dependency Matrix update  |
| **Contract change without ADR**    | DEV30R4   | ADR + baseline amendment  |
| **Skip GOVERNANCE update**         | DEV30R3   | Governance Sync Pipeline  |
| **DEV-31+ without compatibility**  | DEV30R12  | Compatibility Declaration |
| **Circular document refs**         | DEV30R2   | Matrix validation         |
| **Internal cross-package import**  | DEV30R4   | Public contract only      |
| **Missing Document ID**            | §11       | Conformance fix           |
| **Broken cross-links**             | §12 audit | Link repair               |
| **Orphan package without DEV doc** | DEV30R1   | Add to baseline           |
| **Skip audit before release**      | DEV30R8   | Audit Pipeline            |

---

## 19. Integration

### 19.1 Governance stack

| Documento                                                                                                                | Integração                                      |
| ------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)                                                      | Authorization — Apêndice A inventory            |
| [Governance](../GOVERNANCE.md)                                                                                           | Documentation hierarchy — DEV30R3               |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)                                                                 | Gate manifest — DEV30R1                         |
| [Engineering Manual](../ENGINEERING_MANUAL.md)                                                                           | Engineering workflow                            |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                                                                       | Baseline test gates                             |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) DEV-01                                                                 | Package inventory                               |
| [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG-01                      | Implementation authority — extends AR01         |
| [Repository Architecture](../engineering/REPOSITORY_ARCHITECTURE.md) ENG-02                                              | Physical monorepo authority                     |
| [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) ENG-03                                                    | Official package registry                       |
| [Build & Workspace Architecture](../engineering/BUILD_WORKSPACE_ARCHITECTURE.md) ENG-04                                  | Build · workspace · Turbo                       |
| [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md) ENG-05                                              | Dependency graph · import-linter                |
| [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) ENG-06                                | Quality gates · validation · reports            |
| [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG-07                                                    | Test types · matrix · layout                    |
| [Release Engineering Architecture](../engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) ENG-08                            | Release lifecycle · semver · pipelines          |
| [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md) ENG-09                                                  | Supply chain · secrets · security gates         |
| [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md) ENG-10                                        | Logging · metrics · tracing · alerting          |
| [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) ENG-11                    | Performance budgets · profiling · benchmarking  |
| [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) ENG-12                          | Onboarding · CLI · templates · IDE              |
| [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP-01                 | Executable Core SDK · DI · lifecycle · plugins  |
| [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP-02                   | Runtime host · bootstrap · health · recovery    |
| [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP-03       | Memory store · index · providers · snapshots    |
| [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP-04 | Knowledge graph · query · inference · providers |
| [Architecture Index](../architecture/README.md)                                                                          | CA-01→06 catalog                                |

### 19.2 Ownership matrix

| Topic                                        | Owner                                                                                                                                     |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| **Architecture Baseline**                    | **DEV30 (this doc)**                                                                                                                      |
| **BLG Graph schema**                         | **DEV30** (`BLG_*`)                                                                                                                       |
| **Cognitive documents**                      | CA-01→06                                                                                                                                  |
| **Development documents**                    | DEV-01→30                                                                                                                                 |
| **Official release**                         | [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) AR01                                                              |
| **Engineering governance**                   | [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) ENG01                                        |
| **Repository architecture**                  | [Repository Architecture](../engineering/REPOSITORY_ARCHITECTURE.md) ENG13                                                                |
| **Package architecture**                     | [Package Architecture](../engineering/PACKAGE_ARCHITECTURE.md) ENG03                                                                      |
| **Quality assurance**                        | [Quality Assurance Architecture](../engineering/QUALITY_ASSURANCE_ARCHITECTURE.md) ENG06                                                  |
| **Testing architecture**                     | [Testing Architecture](../engineering/TESTING_ARCHITECTURE.md) ENG07                                                                      |
| **Release engineering**                      | [Release Engineering Architecture](../engineering/RELEASE_ENGINEERING_ARCHITECTURE.md) ENG08                                              |
| **Security architecture**                    | [Security Architecture](../engineering/SECURITY_ARCHITECTURE.md) ENG09                                                                    |
| **Observability architecture**               | [Observability Architecture](../engineering/OBSERVABILITY_ARCHITECTURE.md) ENG10                                                          |
| **Performance engineering**                  | [Performance Engineering Architecture](../engineering/PERFORMANCE_ENGINEERING_ARCHITECTURE.md) ENG11                                      |
| **Developer experience**                     | [Developer Experience Architecture](../engineering/DEVELOPER_EXPERIENCE_ARCHITECTURE.md) ENG12                                            |
| **Core SDK implementation**                  | [Core SDK Implementation Architecture](../implementation/CORE_SDK_IMPLEMENTATION_ARCHITECTURE.md) IMP01                                   |
| **Runtime implementation**                   | [Runtime Implementation Architecture](../implementation/RUNTIME_IMPLEMENTATION_ARCHITECTURE.md) IMP02                                     |
| **Memory engine implementation**             | [Memory Engine Implementation Architecture](../implementation/MEMORY_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP03                         |
| **Knowledge engine implementation**          | [Knowledge Engine Implementation Architecture](../implementation/KNOWLEDGE_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP04                   |
| **Intent engine implementation**             | [Intent Engine Implementation Architecture](../implementation/INTENT_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP05                         |
| **Workflow engine implementation**           | [Workflow Engine Implementation Architecture](../implementation/WORKFLOW_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP06                     |
| **Planning engine implementation**           | [Planning Engine Implementation Architecture](../implementation/PLANNING_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP07                     |
| **Task execution engine implementation**     | [Task Execution Engine Implementation Architecture](../implementation/TASK_EXECUTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP08         |
| **Agent coordination engine implementation** | [Agent Coordination Engine Implementation Architecture](../implementation/AGENT_COORDINATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP09 |
| **Tool invocation engine implementation**    | [Tool Invocation Engine Implementation Architecture](../implementation/TOOL_INVOCATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP10       |
| **Session engine implementation**            | [Session Engine Implementation Architecture](../implementation/SESSION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP11                       |
| **Conversation engine implementation**       | [Conversation Engine Implementation Architecture](../implementation/CONVERSATION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP12             |
| **Human interaction engine implementation**  | [Human Interaction Engine Implementation Architecture](../implementation/HUMAN_INTERACTION_ENGINE_IMPLEMENTATION_ARCHITECTURE.md) IMP13   |
| **Documentation hierarchy**                  | GOVERNANCE.md                                                                                                                             |
| **Implementation gate**                      | DOCUMENTATION_MANIFEST.yaml                                                                                                               |

### 19.3 Complete baseline summary

| Domain                       | Count  | IDs                            |
| ---------------------------- | ------ | ------------------------------ |
| **Cognitive Architecture**   | 6      | CA-01 → CA-06                  |
| **Development Architecture** | 30     | DEV-01 → DEV-30                |
| **Architecture Release**     | 1      | AR-01                          |
| **Total normative scope**    | **36** | Baseline v1.0 — frozen by AR01 |

---

## 20. Epilogue

Arquitetura sem baseline é fragmentação. A Architecture Baseline v1.0 é a **referência normativa oficial** — **36 documentos normativos** integrados por contratos explícitos, dependências acíclicas, critérios de conformidade e política de evolução governada.

O [Governance](../GOVERNANCE.md) **hierarquiza documentos**. A **Architecture Baseline** **define contratos**. O [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md) **publica e congela**. A [Engineering Governance Architecture](../engineering/ENGINEERING_GOVERNANCE_ARCHITECTURE.md) **governa a implementação**. O [Monorepo Architecture](MONOREPO_ARCHITECTURE.md) **materializa**.

Sem DEV30, cada camada evoluiria independentemente. Com DEV30, **cada documento pertence à Baseline**, **cada dependência é explícita**, **cada extensão declara compatibilidade** — ponto de partida oficial para DEV-31 e além.

> _"A Architecture Baseline & Governance Architecture estabelece a referência normativa oficial do PE AI Studio, consolidando contratos, dependências, critérios de conformidade e regras de evolução, garantindo estabilidade, auditabilidade, compatibilidade e governança de toda a arquitetura da plataforma."_

---

## Document History

| Version | Date       | Author                   | Changes                                              |
| ------- | ---------- | ------------------------ | ---------------------------------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial Architecture Baseline v1.0 — DEV30-PEAI-2026 |

## Related Documents

| Document                                                                    | Relationship                            |
| --------------------------------------------------------------------------- | --------------------------------------- |
| [Development Index](README.md)                                              | Navigation                              |
| [Governance](../GOVERNANCE.md)                                              | Documentation hierarchy                 |
| [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md)         | Authorization                           |
| [Documentation Manifest](../DOCUMENTATION_MANIFEST.yaml)                    | Gate manifest                           |
| [Monorepo Architecture](MONOREPO_ARCHITECTURE.md)                           | Implementation inventory — DEV01        |
| [Architecture Release 1.0](../../releases/v1.0/ARCHITECTURE_RELEASE.md)     | Official stable release — AR01          |
| [Architecture Inventory](../../releases/v1.0/ARCHITECTURE_INVENTORY.md)     | Complete inventory — Release 1.0        |
| [Dependency Matrix](../../releases/v1.0/DEPENDENCY_MATRIX.md)               | Full dependency matrix — DEV30 §9       |
| [Public Contract Registry](../../releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md) | Public contracts — DEV30 §8             |
| [Cognitive Architecture](../architecture/COGNITIVE_ARCHITECTURE.md)         | CA-01                                   |
| [Testing Strategy](../testing/TESTING_STRATEGY.md)                          | tests/governance/architecture-baseline/ |

## Baseline Pipeline

```
Document Change → Governance Sync → Dependency Check → Conformance → Audit → Release
```
