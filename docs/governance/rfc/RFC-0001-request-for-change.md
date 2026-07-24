# RFC-0001: Request For Change

| Field           | Value                                                                           |
| --------------- | ------------------------------------------------------------------------------- |
| **Document ID** | RFC0001-PEAI-2026                                                               |
| **Status**      | **Draft — Process Template**                                                    |
| **Type**        | Change request process                                                          |
| **Authority**   | [ADR-0001 Architecture Freeze v1.0](../adrs/ADR-0001-architecture-freeze-v1.md) |

---

## Purpose

Describe a **proposed change** to the architecture or engineering standards.

Use this document as the **template**. Each instance copies sections below with a unique instance ID (e.g. `RFC-INST-2026-042`).

---

## Sections (Required)

| #   | Section                | Description                            |
| --- | ---------------------- | -------------------------------------- |
| 1   | **Problem**            | What is broken or missing?             |
| 2   | **Motivation**         | Why change now?                        |
| 3   | **Current State**      | Frozen baseline reference (CA doc IDs) |
| 4   | **Proposed Change**    | Exact delta — no vague scope           |
| 5   | **Alternatives**       | Options evaluated                      |
| 6   | **Impact Analysis**    | Systems · teams · timeline             |
| 7   | **Affected Documents** | GOVERNANCE # · CA · DEV · IMP          |
| 8   | **Affected Packages**  | `packages/*` · `plugins/*`             |
| 9   | **Migration Plan**     | Phased rollout                         |
| 10  | **Risks**              | Technical · organizational             |
| 11  | **Rollback Strategy**  | Revert path                            |

---

## Mandatory Validation

Before submission:

| Gate                    | Required                                                  |
| ----------------------- | --------------------------------------------------------- |
| **12 POST-IT**          | Constitution checklist                                    |
| **3 Pillars**           | ENG02 §2 attestation                                      |
| **ENG02**               | Blueprint compliance assessment                           |
| **Architecture Review** | Scheduled per [RFC-0002](RFC-0002-architecture-review.md) |

If any validation fails → **RFC SHALL NOT proceed**.

---

## Decision Outcomes

| Outcome      | Next step                                      |
| ------------ | ---------------------------------------------- |
| **Accepted** | Implement · update docs · ADR if architectural |
| **Rejected** | Archive RFC · document rationale               |
| **Deferred** | Backlog · revisit date                         |

---

## Mermaid

```mermaid
flowchart TB
    PROBLEM[Problem Identified] --> RFC[RFC-0001 Draft]
    RFC --> VAL{Mandatory Validation}
    VAL -->|fail| STOP[Stop]
    VAL -->|pass| AR[RFC-0002 Architecture Review]
    AR -->|Accepted| IMPL[Implementation]
    AR -->|Rejected| ARCH[Archive]
    AR -->|Deferred| BACKLOG[Backlog]
```

---

## Status

**Draft** — process template; individual RFC instances track their own status.

---

## Related

| Document                                                            | Relationship      |
| ------------------------------------------------------------------- | ----------------- |
| [RFC-0002 Architecture Review](RFC-0002-architecture-review.md)     | Review gate       |
| [Engineering Blueprint](../../engineering/ENGINEERING_BLUEPRINT.md) | ENG02             |
| [GOVERNANCE](../../GOVERNANCE.md)                                   | Process hierarchy |
