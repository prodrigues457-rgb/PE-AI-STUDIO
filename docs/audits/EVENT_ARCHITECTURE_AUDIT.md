# Event-Driven Architecture Audit

**Date:** 2026-07-23  
**Score:** **Event Health 43 / 100** — **FAIL**

---

## Executive Summary

Domain events are **well modeled** (9 PB events, catalog of 35). **Runtime EDA is non-functional:** `EventCollector.collect()` discards events after save; zero subscribers; no bus, outbox, DLQ, or replay.

---

## Validation Matrix

| Criterion                 | Status                         | Score |
| ------------------------- | ------------------------------ | ----- |
| Single publisher origin   | 🟡 4 doc conflicts             | 50    |
| Consumers documented      | ✅ Matrix                      | 80    |
| Consumers implemented     | ❌ Zero                        | 0     |
| Versioning                | 🟡 Schema v1; no wire envelope | 55    |
| Replay                    | ❌                             | 0     |
| Idempotency               | 🟡 Documented only             | 30    |
| Ordering                  | 🟡 Intra-aggregate only        | 45    |
| Eventual consistency      | ❌ No cross-BC flow            | 0     |
| Compensation              | 🟡 Catalog notes               | 40    |
| DLQ                       | ❌                             | 0     |
| Traceability              | ❌                             | 0     |
| Observability (event lag) | ❌                             | 0     |

---

## Critical Code Finding

`EventCollector` in use cases collects domain events then **drops them** — no persistence, no dispatch. Violates ADR-0013 intent.

---

## Event Issues

| Type                      | Examples                                   |
| ------------------------- | ------------------------------------------ |
| Orphan (no consumer impl) | All 9 PB events                            |
| Duplicate naming          | `DocumentIngested` vs `DocumentRegistered` |
| Ownership conflict        | `GeometryReferenceRegistered` PB vs NEXUS  |
| Missing                   | Outbox events, integration envelope v1.2   |
| Unnecessary (future)      | Some catalog EVT-* TBD sections            |

---

## Recommendations (v1.2 Pulse)

1. `DomainEventPublisher` port + in-process bus
2. Outbox table + ADR-0030
3. `ProcessedEventStore` for idempotency
4. ADR-0029 event name reconciliation
5. Publish **after** successful `repository.save()`

---

## Target Post-v1.2

Event Health **≥ 70** required before external pilot integrations.
