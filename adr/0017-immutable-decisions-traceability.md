# ADR-0017: Immutable Decisions and Append-Only Traceability

## Status

Accepted

## Context

Constitution rule 3 states: "Every decision must be traceable." Architectural projects involve hundreds of decisions over months — material choices, spatial configurations, budget allocations, constraint waivers. Decisions are revisited, refined, and occasionally reversed.

If decisions are mutable (updated in place), the audit trail is destroyed. There is no record of what was decided originally, why it changed, or who changed it. This violates the Constitution and makes the platform unsuitable for professional architectural practice where accountability matters.

## Decision

All traceable records in PE AI Studio follow **append-only immutability**:

**Decisions:**
- Immutable once created. Never updated, never deleted.
- Corrections create a new Decision that supersedes the original, referencing it by ID.
- Every Decision requires: AuthorId (Human Actor), Timestamp, Question, Rationale, AlternativesConsidered, Outcome, SourceReferences.

**Other immutable records:**
- Domain events — never deleted. The event log is the audit trail.
- TraceRecords — immutable once written.
- Meetings — append-only. Corrections create new meeting records.
- Critiques — append-only. New evaluations create new Critique entities.

**TraceRecord structure** (produced by every traceable action):
- ActionType, ActorId, Timestamp, EntityRef, Rationale, SourceRefs, AssistedByAI.

Traceability queries supported:
- "Who decided X and why?"
- "What documents support constraint Y?"
- "What was the state of Project Brain at stage Z?"
- "Which AI suggestions were accepted vs rejected?"

## Alternatives Considered

**Mutable decisions with change history (audit log table).**
Rejected because dual storage (current state + history) creates synchronization risk. Append-only single storage is simpler and guarantees the audit trail IS the data, not a copy of it.

**Event sourcing as the sole storage model — no entity records, only events.**
Deferred, not rejected. Event sourcing is compatible with this ADR but adds infrastructure complexity. Phase 1 uses entity records with event supplementation. Full event sourcing may be adopted via future ADR if replay requirements emerge.

**Soft delete with tombstone markers.**
Rejected because tombstones hide data from queries while technically preserving it. Explicit superseding Decisions are more transparent — both the original and the correction are visible.

**Traceability as an optional feature — enabled per office.**
Rejected because Constitution rule 3 is absolute. Traceability is not configurable. It is foundational.

## Consequences

**Positive:**
- Complete, tamper-evident audit trail for professional accountability.
- Decision history tells the story of a project's evolution.
- AI acceptance/rejection patterns are analyzable for quality improvement.
- Superseding pattern is simple to implement and query.

**Negative:**
- Storage grows monotonically — no data deletion reduces storage costs.
- Querying "current effective decision" requires filtering superseded records.
- Developers must internalize append-only semantics — mutation bugs are architectural violations.

**Alignment:** Software Architecture Bible, Chapter 28 (Traceability), Chapter 3 (Constitution).
