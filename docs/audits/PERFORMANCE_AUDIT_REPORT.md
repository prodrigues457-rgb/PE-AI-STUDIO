# Performance & Scalability Audit

**Date:** 2026-07-23  
**Score:** **Performance Readiness 35 / 100** — **FAIL**

---

## Executive Summary

Architecture is **adequate for pilot** (small aggregates, single project). **Structural bottlenecks** not mitigated: monolithic JSONB snapshot, no cache, sync stack, no backpressure, AI/RAG not implemented.

---

## Dimension Scores

| Dimension      | Score |
| -------------- | ----- |
| Latency        | 52    |
| Cache          | 12    |
| Database       | 48    |
| Message broker | 15    |
| AI / Gateway   | 18    |
| RAG            | 22    |
| Embeddings     | 25    |
| Queries        | 42    |
| Serialization  | 50    |
| Scalability    | 45    |
| Throughput     | 46    |
| Backpressure   | 14    |

---

## Future Bottlenecks (BN-01 to BN-10)

1. Snapshot JSON read/write O(n)
2. No Redis cache — every GET hits DB
3. `repository.list()` full table scan
4. Sync FastAPI + blocking I/O
5. AI inline in HTTP (if implemented wrong)
6. Sync event handlers block writes
7. Sequential RAG + KG pipeline
8. Embedding storm on batch upload
9. Hot row concurrent writes (no optimistic lock)
10. Large GET payload without pagination

---

## ATAM Targets vs Current

| Scenario               | Target         | Current                        |
| ---------------------- | -------------- | ------------------------------ |
| ATAM-LAT-001 GET p95   | < 250ms        | OK small / FAIL medium project |
| ATAM-PERF-001          | 600 req/min    | ~200–400 single pod            |
| ATAM-SCAL-001          | 8 pods linear  | Not tested                     |
| ATAM-SCAL-002 AI queue | p95 wait < 30s | N/A                            |

---

## Top 5 Improvements

1. Never inline AI in HTTP — queue only
2. Redis snapshot cache before scaling pilots
3. Pool tuning + load test ATAM-PERF-001
4. Facet refs — move knowledge out of JSONB row
5. Outbox + async handlers (v1.2)

---

## Score by Stage

| Stage                     | Score |
| ------------------------- | ----- |
| v1.1 pilot (1–3 projects) | ~65   |
| v1.4 with AI batch        | ~40   |
| v2.0 10× load             | ~35   |
