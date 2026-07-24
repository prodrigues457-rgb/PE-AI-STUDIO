# Risk Register

## PGM-06 — Registo de Riscos

| Field             | Value                                            |
| ----------------- | ------------------------------------------------ |
| **Document ID**   | PGM06-PEAI-2026                                  |
| **Version**       | 1.0                                              |
| **Status**        | **Normative — Risk Register Authority**          |
| **Owner**         | CTO · Chief Systems Architect                    |
| **Parent**        | [PGM01](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md) |
| **Last Reviewed** | 2026-07-23                                       |

Track: Technical · Architecture · Dependency · Integration · Performance · Memory · Rhino · Grasshopper risks.

**Scale:** Likelihood (L/M/H) · Impact (L/M/H)

---

## Register

| ID    | Category     | Risk                                     | L   | I   | Mitigation                          | Owner           | Status    |
| ----- | ------------ | ---------------------------------------- | --- | --- | ----------------------------------- | --------------- | --------- |
| R-001 | Technical    | TypeScript monorepo bootstrap delays SPR | M   | H   | SPR01 priority · Platform dedicated | Platform Lead   | Open      |
| R-002 | Architecture | Dual Python/TS tracks diverge            | M   | H   | ADR-0001 freeze · PGM tracking      | CTO             | Open      |
| R-003 | Dependency   | Circular package deps at scale           | L   | H   | ENG05 · import-linter               | Architect       | Open      |
| R-004 | Integration  | Rhino plugin host compatibility          | M   | H   | AUT04 · Windows CI matrix           | Rhino Lead      | Open      |
| R-005 | Integration  | GH plugin version drift                  | M   | M   | Pin versions · SPR05 harness        | Parametric Lead | Open      |
| R-006 | Performance  | Memory growth MEM01 unbounded            | M   | M   | MEM09 policies · SPR02              | Memory Lead     | Open      |
| R-007 | Memory       | SQLite scale limits                      | L   | M   | Provider abstraction IMP03          | Memory Lead     | Open      |
| R-008 | Rhino        | Rhino 8/9 API breaking changes           | L   | M   | AUT04 version compat                | Rhino Lead      | Open      |
| R-009 | Grasshopper  | Hops network policy blocks               | M   | M   | AUT03/AUT05 registry                | Security        | Open      |
| R-010 | Architecture | Undocumented RFC bypass                  | L   | H   | ADR-0001 · governance #134          | CTO             | Mitigated |

---

## Rules — PGM06R1–PGM06R10

| Rule            | Statement                                                           |
| --------------- | ------------------------------------------------------------------- |
| **PGM06R1**     | High impact risks **escalate** to CTO weekly.                       |
| **PGM06R2**     | Mitigation **must** have owner and date.                            |
| **PGM06R3–R10** | Review monthly · link PGM04 debt · block release if H/H open · etc. |

---

## Integration Index

| Document                       | Integration |
| ------------------------------ | ----------- |
| [Governance](../GOVERNANCE.md) | #148        |

---

## Document History

| Version | Date       | Author                  | Changes                   |
| ------- | ---------- | ----------------------- | ------------------------- |
| 1.0     | 2026-07-23 | Chief Systems Architect | Initial — PGM06-PEAI-2026 |
