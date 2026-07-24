# Long-Term Memory Architecture

## MEM-10 — Autoridade Máxima sobre Memória Permanente

| Field                | Value                                                                                                                  |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | MEM10-PEAI-2026                                                                                                        |
| **Version**          | 1.0                                                                                                                    |
| **Status**           | **Active — Maximum Long-Term Memory Authority**                                                                        |
| **Owner**            | Chief AI Architect · Chief Product Architect                                                                           |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #165                                             |
| **Parent authority** | [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md) MEM01 · [Memory Architecture](MEMORY_ARCHITECTURE.md) MA |
| **Last Reviewed**    | 2026-07-23                                                                                                             |
| **Nature**           | **Long-term memory architecture** — institutional · cross-project · governance                                         |

**Autoridade:** Formaliza **memória permanente** — persistent memory · knowledge evolution · project reuse · cross-project learning · institutional memory · experience base · pattern library · lessons learned · memory governance · audit.

---

## 1. Long-Term Constructs (`MEM_LT_*`)

| Construct              | Description                              |
| ---------------------- | ---------------------------------------- |
| Persistent Memory      | `MEM_LT-PERS` — survives project close   |
| Knowledge Evolution    | `MEM_LT-EVOL` — promoted MEM02           |
| Project Reuse          | `MEM_LT-REUSE` — template · pattern refs |
| Cross-project Learning | `MEM_LT-XPROJ` — anonymized aggregates   |
| Institutional Memory   | `MEM_LT-INST` — office-wide L02 scope    |
| Experience Base        | `MEM_LT-EXP` — case summaries            |
| Pattern Library        | `MEM_LT-PAT` — design patterns           |
| Lessons Learned        | `MEM_LT-LL` — post-mortem                |
| Memory Governance      | `MEM_LT-GOV` — policies · audit          |

**MEM10R1:** Cross-project **requires** anonymization or explicit consent.

**MEM10R2:** Institutional promote **Human L4+** approval.

---

## 2. Mermaid

```mermaid
flowchart TB
    MEM01[MEM01 Project Close] --> PROMOTE{Promote?}
    PROMOTE -->|yes| MEM10[MEM-10 Long-Term]
    MEM10 --> INST[Institutional L02]
    MEM10 --> PAT[Pattern Library]
    MEM10 --> LL[Lessons Learned]
    MEM10 --> REUSE[Project Reuse Templates]
    MEM10 --> AUD[Memory Governance Audit]
```

---

## 3. Rules — MEM10R1–MEM10R50

| Rule             | Statement                                                                                                                                                                                                                                                                                         |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **MEM10R1**      | Cross-project **anonymize** or consent.                                                                                                                                                                                                                                                           |
| **MEM10R2**      | Institutional **Human L4+**.                                                                                                                                                                                                                                                                      |
| **MEM10R3**      | Pattern library **no** client PII.                                                                                                                                                                                                                                                                |
| **MEM10R4**      | Lessons **link** MEM04 timeline.                                                                                                                                                                                                                                                                  |
| **MEM10R5**      | Reuse **template** semver.                                                                                                                                                                                                                                                                        |
| **MEM10R6**      | Knowledge evolution **MEM02** promote.                                                                                                                                                                                                                                                            |
| **MEM10R7**      | Governance **audit** annual min.                                                                                                                                                                                                                                                                  |
| **MEM10R8**      | Retention **permanent** institutional default.                                                                                                                                                                                                                                                    |
| **MEM10R9**      | Delete institutional **L5** legal.                                                                                                                                                                                                                                                                |
| **MEM10R10**     | MEM10 **subordinate** MA · MEM01.                                                                                                                                                                                                                                                                 |
| **MEM10R11**     | Compatible MEM02 MEM09 · KRN · AUT.                                                                                                                                                                                                                                                               |
| **MEM10R12**     | Export **redact** client identifiers.                                                                                                                                                                                                                                                             |
| **MEM10R13**     | Experience base **confidence** score.                                                                                                                                                                                                                                                             |
| **MEM10R14**     | Pattern **tag** INT01 aligned.                                                                                                                                                                                                                                                                    |
| **MEM10R15**     | Cross-project **opt-in** per L01 client.                                                                                                                                                                                                                                                          |
| **MEM10R16–R50** | Audit permanent · export JSON · CI schema · checklists 100% · no DEV30R12 alter · office scope L02 · multi-tenant isolate · promotional exclude default · event archive · DEC decision patterns anonymized · DES process lessons · compatible DOC INT DES DEC KRN AUT · sprint 2 normative · etc. |

---

## Integration Index

| Document                                                                        | Integration |
| ------------------------------------------------------------------------------- | ----------- |
| [Memory Architecture](MEMORY_ARCHITECTURE.md)                                   | MA          |
| [Project Memory Architecture](PROJECT_MEMORY_ARCHITECTURE.md)                   | MEM01       |
| [Knowledge Memory Engine Architecture](KNOWLEDGE_MEMORY_ENGINE_ARCHITECTURE.md) | MEM02       |
| [Governance](../GOVERNANCE.md)                                                  | #111        |

---

## Document History

| Version | Date       | Author             | Changes                   |
| ------- | ---------- | ------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief AI Architect | Initial — MEM10-PEAI-2026 |
