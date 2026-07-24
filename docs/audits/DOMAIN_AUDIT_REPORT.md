# Domain Model Audit — DDD & Enterprise Architecture

**Date:** 2026-07-23  
**Auditor:** Principal Domain Architect  
**Score:** **Architecture Readiness 71 / 100** — **PASS WITH OBSERVATIONS**

---

## Executive Summary

Strategic domain model is **coherent**: ProjectBrain hub, event+ACL integration, Constitution reflected in code (AuthorshipGuard, immutable Decision). Tactical implementation of Project Brain is **strong DDD**.

**Debt:** document/code alignment on ownership (Workflow, Geometry, Authorship), KnowledgeScope VO vs AR, 0 ACL handlers runtime.

---

## Strengths

- Rich aggregate with invariants, not anemic entities
- Branded types (`ProjectId`, `ActorId`)
- Ports in `domain/ports/` per ADR-0027
- 9 domain events with past-tense naming
- AuthorshipGuard enforces Constitution §2 in code

---

## Critical Findings

| ID   | Issue                                                       | Severity | Evidence                          |
| ---- | ----------------------------------------------------------- | -------- | --------------------------------- |
| D-01 | Workflow inline in PB vs BC Workflow (ADR-0016)             | High     | `WorkflowState` in `ProjectBrain` |
| D-02 | AuthorshipGuard in PB vs Human Actors BC                    | Medium   | Domain service placement          |
| D-03 | `GeometryReferenceRegistered` from PB vs NEXUS              | High     | Code + Catalog note               |
| D-04 | `KnowledgeScope` VO (Bible) vs AR (Catalog)                 | High     | PRD-002 vs AGGREGATE_ROOTS        |
| D-05 | `DocumentIngested` (PRD) vs `DocumentRegistered` (code)     | Medium   | Naming drift                      |
| D-06 | `ProjectStageAdvanced` (Bible) vs `WorkflowAdvanced` (code) | Medium   | Catalog §8 deprecates former      |

---

## Aggregate Assessment

| Aggregate                         | Size                  | Verdict                                  |
| --------------------------------- | --------------------- | ---------------------------------------- |
| ProjectBrain                      | Large (6 collections) | Acceptable v1.1; facet refs needed v1.4+ |
| StudioBrain                       | Planned               | Not implemented                          |
| KnowledgeScope / IntentCollection | Planned               | Ownership TBD                            |

---

## Recommendations

1. ADR-0029: canonical event names + ownership reconciliation
2. Extract Workflow to BC with ACL ref updates (post v1.2)
3. Declare KnowledgeScope as VO with KnowledgeItem AR per Bible
4. Implement first ACL handler in v1.2 as pattern reference

---

## Score Breakdown

| Area                 | Score  |
| -------------------- | ------ |
| Strategic DDD        | 78     |
| Tactical PB          | 85     |
| Cross-BC consistency | 55     |
| Ubiquitous language  | 62     |
| Event model          | 70     |
| **Overall**          | **71** |
