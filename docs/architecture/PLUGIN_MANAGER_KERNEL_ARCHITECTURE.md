# Plugin Manager Kernel Architecture

## KRN-10 — Autoridade Máxima sobre Gestão de Plugins

| Field                | Value                                                                                                                                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Document ID**      | KRN10-PEAI-2026                                                                                                                                                              |
| **Version**          | 1.0                                                                                                                                                                          |
| **Status**           | **Active — Maximum Plugin Manager Authority**                                                                                                                                |
| **Owner**            | Chief Systems Architect · Platform Engineering Lead                                                                                                                          |
| **Issued under**     | [Executive Directive 001](../directives/EXECUTIVE_DIRECTIVE_001.md) — #155                                                                                                   |
| **Parent authority** | [PE AI Core Runtime Architecture](PE_AI_CORE_RUNTIME_ARCHITECTURE.md) KRN01                                                                                                  |
| **Alignment**        | [Rhino Plugin Architecture](../development/RHINO_PLUGIN_ARCHITECTURE.md) DEV04 · [Dependency Resolver Kernel Architecture](DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md) KRN07 |
| **Last Reviewed**    | 2026-07-23                                                                                                                                                                   |
| **Nature**           | **Plugin manager kernel** — manifest · sandbox · permissions · isolation                                                                                                     |

**Autoridade:** Gerencia **plugins e extensões** — manifest · install · activation · dependencies · sandbox · permissions · signature · versioning · updates · isolation.

---

## 1. Plugin Lifecycle (`KRN_PLG_*`)

```
Discover → Verify signature → Resolve deps (KRN07)
    → Install → Activate → Register (KRN09)
    → Running → Deactivate → Uninstall
```

| Concern   | Mechanism                         |
| --------- | --------------------------------- |
| Manifest  | id · version · deps · permissions |
| Sandbox   | Resource limits · API allowlist   |
| Signature | Digital signature verify          |
| Updates   | Semver · migration hook           |
| Isolation | Separate context · crash contain  |

**KRN10R1:** Unsigned plugin **forbidden** production L4+.

**KRN10R2:** Plugin crash **must not** kill kernel — isolate.

---

## 2. Mermaid

```mermaid
flowchart TB
    MAN[Plugin Manifest] --> SIG{Signature OK?}
    SIG -->|no| REJ[Reject]
    SIG -->|yes| K07[KRN07 Deps]
    K07 --> K10[KRN-10 Manager]
    K10 --> SB[Sandbox]
    SB --> ACT[Activate]
    ACT --> K09[KRN09 Register]
```

---

## 3. Rules — KRN10R1–KRN10R50

| Rule             | Statement                                                                                                                                               |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KRN10R1**      | Unsigned **forbidden** L4+ prod.                                                                                                                        |
| **KRN10R2**      | Crash **isolate** — kernel survives.                                                                                                                    |
| **KRN10R3**      | Manifest **schema** validate.                                                                                                                           |
| **KRN10R4**      | Permissions **declare** upfront.                                                                                                                        |
| **KRN10R5**      | Sandbox **default** on.                                                                                                                                 |
| **KRN10R6**      | Deps **via** KRN07.                                                                                                                                     |
| **KRN10R7**      | Register capabilities **via** KRN09.                                                                                                                    |
| **KRN10R8**      | Version **semver**.                                                                                                                                     |
| **KRN10R9**      | Update **migration** script optional.                                                                                                                   |
| **KRN10R10**     | Rollback **previous** version.                                                                                                                          |
| **KRN10R11**     | DEV04 Rhino **native** plugin separate track.                                                                                                           |
| **KRN10R12**     | GH components **register** as capabilities.                                                                                                             |
| **KRN10R13**     | Audit install/activate/uninstall.                                                                                                                       |
| **KRN10R14**     | KRN10 **subordinate** KRN01.                                                                                                                            |
| **KRN10R15**     | Export KRN_PLG JSON.                                                                                                                                    |
| **KRN10R16**     | Max plugins **configurable**.                                                                                                                           |
| **KRN10R17**     | Resource limit CPU/mem declare.                                                                                                                         |
| **KRN10R18**     | Network **deny** default sandbox.                                                                                                                       |
| **KRN10R19**     | Filesystem **allowlist** paths.                                                                                                                         |
| **KRN10R20**     | Human approve L5 third-party.                                                                                                                           |
| **KRN10R21**     | Compatible DEV04 · KRN07 · KRN09.                                                                                                                       |
| **KRN10R22**     | No domain logic in manager.                                                                                                                             |
| **KRN10R23**     | CI schema validate manifest.                                                                                                                            |
| **KRN10R24**     | Checklists 100%.                                                                                                                                        |
| **KRN10R25**     | Retention permanent audit.                                                                                                                              |
| **KRN10R26**     | No DEV30R12 alter.                                                                                                                                      |
| **KRN10R27**     | Sprint 2 normative only.                                                                                                                                |
| **KRN10R28**     | Deterministic load order.                                                                                                                               |
| **KRN10R29**     | Deactivate **drain** in-flight.                                                                                                                         |
| **KRN10R30**     | Conflicting plugin **block** both.                                                                                                                      |
| **KRN10R31–R50** | Tenant plugin namespace · promotional temp plugins logged · event pavilion scoped · signature chain trust store · revoke list · telemetry opt-in · etc. |

---

## Integration Index

| Document                                                                              | Integration |
| ------------------------------------------------------------------------------------- | ----------- |
| [Rhino Plugin Architecture](../development/RHINO_PLUGIN_ARCHITECTURE.md)              | DEV04       |
| [Dependency Resolver Kernel Architecture](DEPENDENCY_RESOLVER_KERNEL_ARCHITECTURE.md) | KRN07       |
| [Capability Registry Kernel Architecture](CAPABILITY_REGISTRY_KERNEL_ARCHITECTURE.md) | KRN09       |
| [Governance](../GOVERNANCE.md)                                                        | #101        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — KRN10-PEAI-2026 |
