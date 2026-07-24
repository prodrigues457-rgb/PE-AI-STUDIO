# Project Memory Architecture

## MEM-01 — Autoridade Máxima sobre Memória Principal do Projeto

| Field                | Value                                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------------------------ |
| **Document ID**      | MEM01-PEAI-2026                                                                                        |
| **Version**          | 1.0                                                                                                    |
| **Status**           | **Active — Maximum Project Memory Authority**                                                          |
| **Owner**            | Chief AI Architect · Chief Cognitive Architect                                                         |
| **Co-owners**        | Chief Software Architect · Domain Intelligence Lead                                                    |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #156                             |
| **Implements**       | **POST-IT 10** · **POST-IT 11** · **POST-IT 12** — Project Memory Domain                               |
| **Parent authority** | [Memory Architecture](MEMORY_ARCHITECTURE.md) MA · [Cognitive Architecture](COGNITIVE_ARCHITECTURE.md) |
| **Sibling engines**  | MEM02–MEM10 (see Integration Index)                                                                    |
| **Kernel alignment** | [Context Kernel Architecture](CONTEXT_KERNEL_ARCHITECTURE.md) KRN08                                    |
| **Last Reviewed**    | 2026-07-23                                                                                             |
| **Horizon**          | Permanent — evolves via EDR + ADR + versioned amendment                                                |
| **Nature**           | **Project memory architecture** — hierarchy · graph · snapshots — not storage technology               |

**Autoridade:** Define a **memória principal do projeto**. Toda informação **organizada por contexto** na hierarquia obrigatória abaixo.

---

## Distinção inviolável

| Documento                                                       | Escopo                                     |
| --------------------------------------------------------------- | ------------------------------------------ |
| **MEM01 (este doc)**                                            | Project memory · hierarchy · project graph |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                   | Cognitive memory types · cycle — MA        |
| [Knowledge Graph Architecture](KNOWLEDGE_GRAPH_ARCHITECTURE.md) | Semantic representation — KGA              |
| MEM02–MEM10                                                     | Specialized memory engines                 |

---

## Princípio Arquitetural Oficial

> _"Toda informação do projecto tem endereço. Sem hierarquia não há memória — há caos."_

---

## 1. Mandatory Hierarchy (`MEM_HIER_*`)

```
Cliente
  ↓ Organização
  ↓ Projeto
  ↓ Empreendimento
  ↓ Fase
  ↓ Disciplina
  ↓ Documento
  ↓ Elemento
  ↓ Objeto
  ↓ Histórico
```

| Level          | ID prefix | Example              |
| -------------- | --------- | -------------------- |
| Cliente        | `MEM-L01` | Client org id        |
| Organização    | `MEM-L02` | Business unit        |
| Projeto        | `MEM-L03` | Project uuid         |
| Empreendimento | `MEM-L04` | Site · building      |
| Fase           | `MEM-L05` | Concept · DD · CD    |
| Disciplina     | `MEM-L06` | Arch · struct · MEP  |
| Documento      | `MEM-L07` | Drawing · report     |
| Elemento       | `MEM-L08` | Room · facade zone   |
| Objeto         | `MEM-L09` | Geometry ref · claim |
| Histórico      | `MEM-L10` | Version · event log  |

**MEM01R1:** Every memory object **must** attach to **≥ MEM-L03 Projeto** — lower levels optional by type.

**MEM01R2:** Hierarchy path **immutable** once committed — amend via new object + link.

---

## 2. Memory Objects · Project Graph

| Construct      | Schema         | Description                             |
| -------------- | -------------- | --------------------------------------- |
| Memory Object  | `MEM_OBJ_*`    | Typed record at hierarchy node          |
| Project Graph  | `MEM_PGRAPH_*` | Nodes = MEM_OBJ · edges = relationships |
| Metadata       | `MEM_META_*`   | Key-value · provenance · timestamps     |
| Relationships  | `MEM_REL_*`    | parent · derived · supersedes           |
| Tags           | `MEM_TAG_*`    | Faceted classification                  |
| Semantic Links | `MEM_SLINK_*`  | Cross-ref INT · KGA claims              |

**MEM01R3:** Project graph **must** be acyclic on `supersedes` edges.

**MEM01R4:** Semantic links **must** cite source engine (MEM02 · INT · DOC).

---

## 3. History · Context · Snapshots · Checkpoints

| Artifact   | ID           | Use                        |
| ---------- | ------------ | -------------------------- |
| History    | `MEM_HIST_*` | Append-only event stream   |
| Context    | `MEM_CTX_*`  | Active scope envelope      |
| Snapshot   | `MEM_SNAP_*` | Immutable point-in-time    |
| Checkpoint | `MEM_CHK_*`  | Recovery · rollback anchor |

```
Write MEM_OBJ → Append MEM_HIST → Update MEM_PGRAPH
    → On gate: MEM_SNAP → optional MEM_CHK
```

**MEM01R5:** Snapshot **mandatory** at phase transition DES01.

**MEM01R6:** Checkpoint **before** AUT destructive operations.

---

## 4. Mermaid

### 4.1 Hierarchy

```mermaid
flowchart TB
    C[Cliente L01] --> O[Organização L02]
    O --> P[Projeto L03]
    P --> E[Empreendimento L04]
    E --> F[Fase L05]
    F --> D[Disciplina L06]
    D --> DOC[Documento L07]
    DOC --> EL[Elemento L08]
    EL --> OBJ[Objeto L09]
    OBJ --> H[Histórico L10]
```

### 4.2 Project memory stack

```mermaid
flowchart LR
    subgraph MEM01["MEM-01 Project Memory"]
        HIER[Hierarchy]
        GRAPH[Project Graph]
        SNAP[Snapshots]
    end
    subgraph Engines["MEM Engines"]
        M2[MEM02 Knowledge]
        M3[MEM03 Client]
        M4[MEM04 Design History]
        M5[MEM05 Search]
    end
    subgraph Domains["Domains"]
        DOC[DOC]
        INT[INT]
        DES[DES]
        DEC[DEC]
        KRN[KRN08]
        AUT[AUT]
    end
    HIER --> GRAPH
    GRAPH --> Engines
    Engines --> Domains
    SNAP --> AUT
```

---

## 5. Rules — MEM01R1–MEM01R50

| Rule         | Statement                                               |
| ------------ | ------------------------------------------------------- |
| **MEM01R1**  | Every object **≥ Projeto** anchor.                      |
| **MEM01R2**  | Hierarchy path **immutable** — amend via link.          |
| **MEM01R3**  | `supersedes` graph **acyclic**.                         |
| **MEM01R4**  | Semantic links **cite** source.                         |
| **MEM01R5**  | Snapshot **mandatory** phase transition.                |
| **MEM01R6**  | Checkpoint **before** AUT destructive ops.              |
| **MEM01R7**  | MEM01 **subordinate** MA policy.                        |
| **MEM01R8**  | MEM01 **orchestrates** MEM02–MEM10.                     |
| **MEM01R9**  | No duplicate canonical object same path+type.           |
| **MEM01R10** | Tags **normalized** vocabulary.                         |
| **MEM01R11** | Metadata **provenance** mandatory.                      |
| **MEM01R12** | History **append-only**.                                |
| **MEM01R13** | Context **via** KRN08 envelope.                         |
| **MEM01R14** | DOC01 facts **map** to MEM_OBJ.                         |
| **MEM01R15** | DEC decisions **link** MEM_HIST.                        |
| **MEM01R16** | DES artifacts **register** MEM-L07+.                    |
| **MEM01R17** | INT claims **MEM_SLINK** not duplicate KGA.             |
| **MEM01R18** | AUT execution **read** snapshot ref.                    |
| **MEM01R19** | Cross-project **forbidden** without MEM10 policy.       |
| **MEM01R20** | Client data **MEM03** namespace.                        |
| **MEM01R21** | PII **ACL** on MEM_OBJ.                                 |
| **MEM01R22** | Export MEM_* **JSON** stable.                           |
| **MEM01R23** | Audit **permanent**.                                    |
| **MEM01R24** | Retention **MA** aligned.                               |
| **MEM01R25** | Delete **soft** — tombstone MEM_HIST.                   |
| **MEM01R26** | Hard delete **Human L5** only.                          |
| **MEM01R27** | Multi-tenant **isolate** L01–L03.                       |
| **MEM01R28** | CRS on geometric MEM_OBJ.                               |
| **MEM01R29** | Phase enum **DES01** aligned.                           |
| **MEM01R30** | Discipline enum **INT01** aligned.                      |
| **MEM01R31** | Checkpoint max **50** per project active.               |
| **MEM01R32** | Snapshot **compress** via MEM09 optional.               |
| **MEM01R33** | Search **via** MEM05 index.                             |
| **MEM01R34** | Version graph **via** MEM06.                            |
| **MEM01R35** | Retrieval **via** MEM08 policy.                         |
| **MEM01R36** | Embeddings **via** MEM07.                               |
| **MEM01R37** | Long-term promote **via** MEM10.                        |
| **MEM01R38** | MEM01 **compatible** DOC · INT · DES · DEC · KRN · AUT. |
| **MEM01R39** | MEM01 **does not alter** DEV30R12.                      |
| **MEM01R40** | LLM writes **provisional** until gate.                  |
| **MEM01R41** | Human confirm **canonical** promotion.                  |
| **MEM01R42** | Promotional project **shorter** retention — logged.     |
| **MEM01R43** | Event pavilion **time-box** scope.                      |
| **MEM01R44** | Checklist hierarchy **100%** path valid.                |
| **MEM01R45** | Graph query **max depth 12**.                           |
| **MEM01R46** | Deterministic read **same snapshot**.                   |
| **MEM01R47** | CI schema validate MEM_OBJ.                             |
| **MEM01R48** | Sprint 2 **normative only**.                            |
| **MEM01R49** | Conflict merge **MEM06** escalate.                      |
| **MEM01R50** | Retention permanent — project memory audit.             |

---

## Integration Index

| Document                                                                              | Integration |
| ------------------------------------------------------------------------------------- | ----------- |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                         | Parent — MA |
| [Knowledge Memory Engine Architecture](KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md)       | MEM02       |
| [Client Memory Engine Architecture](CLIENT_MEMORY_ENGINE_ARCHITECTURE.md)             | MEM03       |
| [Design History Engine Architecture](DESIGN_HISTORY_ENGINE_ARCHITECTURE.md)           | MEM04       |
| [Semantic Search Engine Architecture](SEMANTIC_SEARCH_ENGINE_ARCHITECTURE.md)         | MEM05       |
| [Version Graph Engine Architecture](VERSION_GRAPH_ENGINE_ARCHITECTURE.md)             | MEM06       |
| [Embedding Engine Architecture](EMBEDDING_ENGINE_ARCHITECTURE.md)                     | MEM07       |
| [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md)                     | MEM08       |
| [Memory Optimization Engine Architecture](MEMORY_OPTIMIZATION_ENGINE_ARCHITECTURE.md) | MEM09       |
| [Long-Term Memory Architecture](LONG_TERM_MEMORY_ARCHITECTURE.md)                     | MEM10       |
| [Governance](../GOVERNANCE.md)                                                        | #102        |

---

## Document History

| Version | Date       | Author             | Changes                                          |
| ------- | ---------- | ------------------ | ------------------------------------------------ |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM01-PEAI-2026 — POST-IT 10 · 11 · 12 |
