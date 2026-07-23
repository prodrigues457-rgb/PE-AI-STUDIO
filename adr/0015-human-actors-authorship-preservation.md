# ADR-0015: Human Actors and Authorship Preservation

## Status

Accepted

## Context

The Constitution establishes two inviolable rules: "Human authorship is preserved" (rule 2) and "AI assists, never replaces the architect" (rule 5). The Architecture Review mandated explicit modeling of people in Project Brain: Client, Architect, Commercial Team, Supplier, Builder, Visitor, and Stakeholder.

Without first-class Human Actor entities, authorship devolves to string fields ("created_by: admin") or user account IDs that conflate authentication with domain identity. AI systems could be assigned authorship without explicit guards.

## Decision

**Human Actors** are first-class domain entities in PE AI Studio — not user accounts, not API tokens, not AI personas.

Actor roles: Client, Architect, CommercialTeam, Supplier, Builder, Visitor, Stakeholder.

Authorship rules enforced by the **AuthorshipGuard** domain service:
1. Every Decision must have a HumanActor as author. AI cannot be listed as author.
2. AI assistance is recorded via `AssistedByAI: true` on AuthorshipAttribution — never as authorship.
3. Documents record `UploadedBy: HumanActorId`.
4. Meetings record participants as HumanActor references.
5. Geometry References record `CreatedBy: HumanActorId`.
6. Intent must be declared by a Human Actor.
7. Genome principles must be approved by a Human Actor before entering Studio Brain.

Scope:
- Project Brain contains actors involved in that project.
- Studio Brain contains the firm-wide team roster.
- An actor may exist in both scopes with different roles.

## Alternatives Considered

**User account system as the actor model — authentication IS the domain identity.**
Rejected because authentication concerns (passwords, tokens, sessions) must not pollute the domain. A supplier may be a Human Actor without having a platform login. Domain identity and authentication identity are separate bounded contexts.

**String-based authorship fields ("author": "John Smith").**
Rejected because strings are not enforceable. AuthorshipGuard cannot validate that "John Smith" is a human. No role information, no cross-referencing, no event traceability.

**AI as a special actor role with limited permissions.**
Rejected because even a limited AI role creates the perception of AI authorship. AI is recorded as assistant (`AssistedByAI: true`), never as an actor with a role.

**Implicit authorship — whoever is logged in is the author.**
Rejected because it fails for async operations, event-driven processing, and API integrations. Explicit attribution is required for Constitution rule 3 (traceability).

## Consequences

**Positive:**
- Constitution rules 2 and 5 are enforceable at the domain level, not just UI policy.
- Full traceability of who did what across all project facets.
- AI participation is visible but clearly distinguished from human authorship.
- Supports future scenarios where actors exist without platform accounts (clients, visitors).

**Negative:**
- Actor registration is a prerequisite for most operations — adds setup step.
- AuthorshipGuard must be invoked consistently across all write operations — missed invocation is a bug.
- Mapping between authentication users and Human Actors requires a separate integration.

**Alignment:** Software Architecture Bible, Chapter 17 (Human Actors), Chapter 3 (Constitution).
