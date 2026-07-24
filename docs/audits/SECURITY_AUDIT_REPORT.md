# Security Architecture Audit

**Date:** 2026-07-23  
**Score:** **Security Readiness 27 / 100** — **CRITICAL FAIL**

---

## Executive Summary

Platform is **engineering release v1.1.0**, not security-hardened. **No authentication, no authorization, no RBAC.** API exposes project data to any caller with network access.

---

## OWASP API Top 10 (selected)

| Risk                             | Status                           | Evidence                                |
| -------------------------------- | -------------------------------- | --------------------------------------- |
| API1 Broken Object Level Auth    | 🔴 FAIL                          | GET `/project-brains/{id}` open         |
| API2 Broken Authentication       | 🔴 FAIL                          | No auth middleware                      |
| API3 Broken Property Auth        | 🟡 N/A minimal surface           |                                         |
| API4 Unrestricted Resource       | 🔴 FAIL                          | No rate limits                          |
| API5 Broken Function Auth        | 🔴 FAIL                          | POST open                               |
| API6 Unrestricted sensitive flow | 🔴 FAIL                          |                                         |
| API7 SSRF                        | 🟢 Low risk current scope        |                                         |
| API8 Misconfiguration            | 🔴 FAIL                          | `/docs` exposed, default memory adapter |
| API9 Improper inventory          | 🟡 OpenAPI exists                |                                         |
| API10 Unsafe consumption         | 🟡 N/A no external callbacks yet |                                         |

---

## Additional Findings

| Finding                                   | Severity         |
| ----------------------------------------- | ---------------- |
| `created_by` from request body (spoofing) | Critical         |
| No JWT / API key (Phase 4 not done)       | Critical         |
| Plain text logs, no PII scrub             | High             |
| No pip-audit / Dependabot in CI           | Medium           |
| Secrets via plain env vars only           | Medium           |
| LGPD: no DPA technical controls           | High (real data) |
| AI prompt injection                       | High (v1.4+)     |

---

## Positive Controls

- Generic 500 handler (no stack trace leak)
- AuthorshipGuard rejects AI as decision author (domain)
- import-linter prevents domain→ai_gateway
- ADR-0015 authorship separation documented

---

## Recommendations

| Priority | Action                       | Release   |
| -------- | ---------------------------- | --------- |
| P0       | JWT middleware all endpoints | v1.3      |
| P0       | ActorId from token, not body | v1.3      |
| P1       | pip-audit CI                 | Immediate |
| P1       | Disable `/docs` in prod      | v1.3      |
| P2       | RBAC by studio               | v2.5      |
| P2       | Log PII scrub                | v1.5      |

---

## Pilot Gate

**No external pilot** until Security Readiness **≥ 60** (v1.3 Identity minimum).
