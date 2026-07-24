# Dependency Resolver Kernel Architecture

## KRN-07 — Autoridade Máxima sobre Resolução de Dependências

| Field                | Value                                                                       |
| -------------------- | --------------------------------------------------------------------------- |
| **Document ID**      | KRN07-PEAI-2026                                                             |
| **Version**          | 1.0                                                                         |
| **Status**           | **Active — Maximum Dependency Resolver Authority**                          |
| **Owner**            | Chief Systems Architect · Platform Engineering Lead                         |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #152  |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01 |
| **Alignment**        | [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md) ENG05  |
| **Last Reviewed**    | 2026-07-23                                                                  |
| **Nature**           | **Dependency resolver** — module graph · version · lazy load                |

**Autoridade:** Resolve **dependências entre módulos** — graph · circular detection · version compatibility · lazy loading · validation.

---

## 1. Dependency Graph (`KRN_DEP_*`)

| Operation      | Description                  |
| -------------- | ---------------------------- |
| Build graph    | Modules · services · plugins |
| Cycle detect   | Tarjan / DFS — block boot    |
| Version check  | Semver compatibility matrix  |
| Module resolve | Ordered load sequence        |
| Lazy load      | On-first-use optional        |

**KRN07R1:** Circular dependency **forbidden** — boot fail.

**KRN07R2:** Version mismatch **block** unless override policy L5.

---

## 2. Mermaid

```mermaid
flowchart TB
    MOD[Modules] --> K07[KRN-07 Resolver]
    K07 --> GRAPH[Dependency Graph]
    GRAPH --> CYC{Cycles?}
    CYC -->|yes| FAIL[Boot Fail]
    CYC -->|no| VER[Version Check]
    VER --> ORDER[Load Order]
    ORDER --> K01[KRN01 Boot]
```

---

## 3. Rules — KRN07R1–KRN07R50

| Rule             | Statement                                                                                                                                                                                                                                                                              |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN07R1**      | Circular deps **boot fail**.                                                                                                                                                                                                                                                           |
| **KRN07R2**      | Version mismatch **block** default.                                                                                                                                                                                                                                                    |
| **KRN07R3**      | Load order **deterministic**.                                                                                                                                                                                                                                                          |
| **KRN07R4**      | Lazy load **declare** per module.                                                                                                                                                                                                                                                      |
| **KRN07R5**      | Plugin deps **via** KRN10 manifest.                                                                                                                                                                                                                                                    |
| **KRN07R6**      | Service deps **via** KRN01 registry.                                                                                                                                                                                                                                                   |
| **KRN07R7**      | ENG05 **align** package graph.                                                                                                                                                                                                                                                         |
| **KRN07R8**      | Optional deps **soft** link.                                                                                                                                                                                                                                                           |
| **KRN07R9**      | Missing hard dep **fail**.                                                                                                                                                                                                                                                             |
| **KRN07R10**     | Graph **snapshot** at boot.                                                                                                                                                                                                                                                            |
| **KRN07R11**     | Hot add module **re-resolve**.                                                                                                                                                                                                                                                         |
| **KRN07R12**     | Validation **pre** load.                                                                                                                                                                                                                                                               |
| **KRN07R13**     | Export KRN_DEP JSON.                                                                                                                                                                                                                                                                   |
| **KRN07R14**     | Audit graph permanent.                                                                                                                                                                                                                                                                 |
| **KRN07R15**     | KRN07 **subordinate** KRN01.                                                                                                                                                                                                                                                           |
| **KRN07R16–R50** | Max depth 32 · semver only · pre-release warn · conflicting versions escalate · plugin isolate · tenant modules separate · no domain logic · CI schema · checklists 100% · retention permanent · no DEV30R12 alter · compatible ENG05 · dev override logged · production strict · etc. |

---

## Integration Index

| Document                                                                    | Integration |
| --------------------------------------------------------------------------- | ----------- |
| [Dependency Architecture](../engineering/DEPENDENCY_ARCHITECTURE.md)        | ENG05       |
| [Plugin Manager Kernel Architecture](PLUGIN_MANAGER_KERNEL_ARCHITECTURE.md) | KRN10       |
| [Governance](../GOVERNANCE.md)                                              | #98         |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN07-PEAI-2026 |
