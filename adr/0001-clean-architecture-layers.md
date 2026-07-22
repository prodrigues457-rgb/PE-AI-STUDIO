# ADR-0001: Clean Architecture Four-Layer Structure

## Status

Accepted

## Context

PE AI Studio is a complex platform with multiple cognitive engines, external execution systems (Rhino, Grasshopper), AI providers, and persistent storage. Without strict layer separation, business rules leak into infrastructure, frameworks pollute the domain, and the platform becomes untestable and vendor-locked.

The Constitution requires that business logic remain completely independent from Rhino. The product philosophy demands modular architecture where every module is independent. The platform must support Test Driven Development and long-term evolution across dozens of bounded contexts.

A structural decision is needed: how to organize code within every bounded context so that dependencies always point inward and the domain remains pure.

## Decision

Every bounded context in PE AI Studio follows a four-layer Clean Architecture structure:

1. **Domain Layer** — Entities, value objects, domain events, domain services, and port interfaces. Pure Python. No external dependencies.
2. **Application Layer** — Use cases, command/query handlers, transaction boundaries. Depends on domain only.
3. **Infrastructure Layer** — Repository implementations, parsers, AI clients, engine adapters, database access. Implements domain ports.
4. **API Layer** — HTTP routes, DTOs, dependency injection wiring. Depends on application layer.

Dependency direction is strictly inward: `API → Application → Domain ← Infrastructure`.

Cross-cutting patterns mandated:
- Repository Pattern for all persistence
- Dependency Injection via composition root
- SOLID principles throughout
- Port/adapter pattern at every external boundary

## Alternatives Considered

**Hexagonal Architecture (Ports and Adapters) as the primary model.**
Rejected as the sole model because Clean Architecture provides clearer layer naming and dependency rules that map directly to folder structure. Hexagonal concepts are absorbed via the port/adapter pattern within Clean Architecture layers.

**Three-layer architecture (Presentation, Business, Data).**
Rejected because it collapses domain and application concerns, making use case orchestration and business rules indistinguishable. This leads to fat service classes and untestable logic.

**Microservices with independent repositories per engine.**
Rejected for Phase 1. The platform is a modular monorepo with bounded contexts. Microservices may be considered later via ADR when deployment scale requires it. Premature distribution adds operational complexity without current benefit.

**No enforced layer structure — convention only.**
Rejected because conventions erode under delivery pressure. Automated import boundary enforcement requires explicit layers.

## Consequences

**Positive:**
- Domain logic is fully unit-testable without databases, HTTP, AI, or Rhino.
- Infrastructure components (AI provider, graph DB, execution engine) are swappable without domain changes.
- New engineers and AI agents can navigate any module using the same layer pattern.
- Import boundary enforcement via CI becomes straightforward.

**Negative:**
- More folders and files per bounded context than a flat structure.
- Composition root (DI wiring) adds initial setup overhead.
- Strict layering can feel verbose for very simple CRUD operations.

**Alignment:** Software Architecture Bible, Chapter 19 (Clean Architecture), Chapter 20 (Folder Organization), Chapter 21 (Dependency Rules).
