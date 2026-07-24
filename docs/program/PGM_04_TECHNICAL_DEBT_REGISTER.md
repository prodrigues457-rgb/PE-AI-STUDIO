# Technical Debt Register

## PGM-04 — Registo de Dívida Técnica

| Field             | Value                                            |
| ----------------- | ------------------------------------------------ |
| **Document ID**   | PGM04-PEAI-2026                                  |
| **Version**       | 1.0                                              |
| **Status**        | **Normative — Technical Debt Authority**         |
| **Owner**         | Chief Software Architect                         |
| **Parent**        | [PGM01](PGM_01_MASTER_IMPLEMENTATION_ROADMAP.md) |
| **Last Reviewed** | 2026-07-23                                       |

---

## Register

| ID     | Description                                 | Origin    | Priority | Impact                      | Est. Cost | Mitigation                | Resolution Sprint | Status       |
| ------ | ------------------------------------------- | --------- | -------- | --------------------------- | --------- | ------------------------- | ----------------- | ------------ |
| TD-001 | Dual track Python MEP vs TypeScript SPR     | ADR-0001  | High     | Team focus split            | 4 wks     | Parallel until SPR01 done | SPR01             | Open         |
| TD-002 | `src/` legacy vs `packages/` target         | ENG02R7   | High     | Structure drift             | 2 wks     | Freeze new src/ cognitive | SPR01             | Open         |
| TD-003 | `packages/` not on disk                     | ENG02     | Critical | SPR blocked                 | 1 sprint  | **BOOT00** bootstrap      | BOOT00            | Open         |
| TD-004 | Event bus collected not dispatched          | MEP S2    | Medium   | No async workflows          | 1 sprint  | MEP S4 or KRN integration | SPR07             | Open         |
| TD-005 | Architecture tests not in CI                | ADR-0023  | Medium   | Boundary drift              | 1 wk      | ENG07 gate                | MEP S14           | Open         |
| TD-006 | studio/ rename pending                      | ADR-0019  | Low      | Naming confusion            | 3 d       | ADR execution             | TBD               | Open         |
| TD-007 | Dual ADR namespaces adr/ vs governance/adrs | PGM setup | Low      | Navigation                  | 1 d       | README distinction        | Done              | **Resolved** |
| TD-008 | InMemory-only Project Brain prod path       | ADR-0028  | Medium   | No prod persistence default | 1 sprint  | MEP persistence           | MEP S3+           | Open         |

**Priority:** Critical · High · Medium · Low  
**Status:** Open · In Progress · Resolved · Accepted

---

## Rules — PGM04R1–PGM04R10

| Rule            | Statement                                                                                    |
| --------------- | -------------------------------------------------------------------------------------------- |
| **PGM04R1**     | New debt **must** register within 48h of discovery.                                          |
| **PGM04R2**     | Critical debt **blocks** release per PGM05.                                                  |
| **PGM04R3–R10** | Resolution sprint mandatory · owner assigned · review monthly · Accepted requires CTO · etc. |

---

## Integration Index

| Document                       | Integration |
| ------------------------------ | ----------- |
| [Governance](../GOVERNANCE.md) | #146        |

---

## Document History

| Version | Date       | Author                   | Changes                   |
| ------- | ---------- | ------------------------ | ------------------------- |
| 1.0     | 2026-07-23 | Chief Software Architect | Initial — PGM04-PEAI-2026 |
