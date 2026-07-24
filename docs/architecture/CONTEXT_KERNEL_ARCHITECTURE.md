# Context Kernel Architecture

## KRN-08 — Autoridade Máxima sobre Gestão de Contexto Global

| Field                | Value                                                                                                        |
| -------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Document ID**      | KRN08-PEAI-2026                                                                                              |
| **Version**          | 1.0                                                                                                          |
| **Status**           | **Active — Maximum Context Kernel Authority**                                                                |
| **Owner**            | Chief Systems Architect · Chief Cognitive Architect                                                          |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #153                                   |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01                                  |
| **Alignment**        | [Memory Architecture](MEMORY_ARCHITECTURE.md) MA · [Context Engine](../ai/CONTEXT_ENGINE.md) · DEV27 Session |
| **Last Reviewed**    | 2026-07-23                                                                                                   |
| **Nature**           | **Context engine kernel** — runtime context scopes — not domain knowledge                                    |

**Autoridade:** Gerencia **contexto global** — user · project · session · agent · memory · execution · isolation · merge · propagation.

---

## Distinção inviolável

| Documento                                 | Escopo                                    |
| ----------------------------------------- | ----------------------------------------- |
| **KRN08**                                 | Runtime context **storage · propagation** |
| [Context Engine](../ai/CONTEXT_ENGINE.md) | Cognitive context **process**             |
| MA                                        | Memory **persistence** model              |

---

## 1. Context Scopes (`KRN_CTX_*`)

| Scope     | ID             | Contents                 |
| --------- | -------------- | ------------------------ |
| User      | `KRN_CTX-USER` | Identity · prefs         |
| Project   | `KRN_CTX-PROJ` | Project id · phase · CRS |
| Session   | `KRN_CTX-SES`  | DEV27 session ref        |
| Agent     | `KRN_CTX-AGT`  | Active agent · task      |
| Memory    | `KRN_CTX-MEM`  | Snapshot handles MA      |
| Execution | `KRN_CTX-EXEC` | Graph · workflow run id  |

**KRN08R1:** Context isolation **mandatory** between tenants.

**KRN08R2:** Merge **explicit** — no silent overwrite.

---

## 2. Propagation · Merge

```
Parent context → Child spawn (copy-on-write)
    → Propagate: correlation · project · session
    → Merge: policy · conflict log
```

---

## 3. Mermaid

```mermaid
flowchart TB
    USER[User Context] --> PROJ[Project Context]
    PROJ --> SES[Session Context]
    SES --> EXEC[Execution Context]
    EXEC --> AGT[Agent Context]
    MEM[Memory Context] --> EXEC
    K08[KRN-08 Engine] --> USER & PROJ & SES & EXEC & AGT & MEM
```

---

## 4. Rules — KRN08R1–KRN08R50

| Rule             | Statement                                                                                                                                                                                                                                                       |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN08R1**      | Tenant isolation mandatory.                                                                                                                                                                                                                                     |
| **KRN08R2**      | Merge explicit — log conflicts.                                                                                                                                                                                                                                 |
| **KRN08R3**      | Correlation ID **root** in execution ctx.                                                                                                                                                                                                                       |
| **KRN08R4**      | Propagation **default** project+session.                                                                                                                                                                                                                        |
| **KRN08R5**      | Agent ctx **child** execution ctx.                                                                                                                                                                                                                              |
| **KRN08R6**      | Memory handles **refs only** — not full KG.                                                                                                                                                                                                                     |
| **KRN08R7**      | No INT · DES content in kernel ctx store.                                                                                                                                                                                                                       |
| **KRN08R8**      | Context **versioned** on merge.                                                                                                                                                                                                                                 |
| **KRN08R9**      | TTL **session** configurable.                                                                                                                                                                                                                                   |
| **KRN08R10**     | Export KRN_CTX JSON.                                                                                                                                                                                                                                            |
| **KRN08R11**     | KRN08 **subordinate** KRN01.                                                                                                                                                                                                                                    |
| **KRN08R12**     | Compatible MA · DEV27 · AUT01.                                                                                                                                                                                                                                  |
| **KRN08R13**     | PII **redact** logs.                                                                                                                                                                                                                                            |
| **KRN08R14**     | Client confidential **ACL**.                                                                                                                                                                                                                                    |
| **KRN08R15**     | Fork ctx **immutable** parent at fork time.                                                                                                                                                                                                                     |
| **KRN08R16–R50** | Max merge depth 8 · snapshot on checkpoint · restore on recovery · audit permanent · checklists 100% · no DEV30R12 alter · retention permanent · multi-agent isolate · promotional scope flag · event time-box · compatible DOC DEC · KRN04 context flow · etc. |

---

## Integration Index

| Document                                                          | Integration                                   |
| ----------------------------------------------------------------- | --------------------------------------------- |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                     | MA — cognitive umbrella                       |
| [Retrieval Engine Architecture](RETRIEVAL_ENGINE_ARCHITECTURE.md) | MEM08 — context assembly · retrieval policies |
| [Context Engine](../ai/CONTEXT_ENGINE.md)                         | Cognitive process                             |
| [Governance](../GOVERNANCE.md)                                    | #99                                           |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN08-PEAI-2026 |
