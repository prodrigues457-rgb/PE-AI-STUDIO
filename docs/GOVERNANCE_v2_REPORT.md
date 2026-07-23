# Governance v2.0 Report

**Document type:** Governance remediation record  
**Date:** 2026-07-22  
**Deliverable:** [GOVERNANCE.md](GOVERNANCE.md) v2.0  
**Status:** Complete

---

## 1. Executive Summary

[GOVERNANCE.md](GOVERNANCE.md) was rewritten from v1.0 to v2.0 to become the **official governance authority** for PE AI Studio. The document now aligns with the Constitution, Architecture Bible, Architecture Index, ADR registry (0001–0027), layer documentation, and C4 — and removes obsolete `shared/contracts/` guidance and Sprint 0 completion assumptions.

| Metric | v1.0 | v2.0 |
|--------|------|------|
| Lines | ~108 | ~280 |
| Authority hierarchy | Absent | §1 complete |
| Ownership sections | Absent | Architecture + documentation + layer |
| Review workflows | Partial (RFC only) | Architecture + documentation |
| `shared/contracts/` | **Approved (wrong)** | **Forbidden** |
| ADR references | 0024 only | 0001, 0019–0027 key set |
| Conflict resolution | Absent | §3 with diagram |

---

## 2. Removed (Obsolete Content)

| v1.0 content | Reason removed |
|--------------|----------------|
| `shared/contracts/` in approved shared kernel tree | Contradicted ADR-0026, Architecture Index, Shared Contracts audit |
| Implicit Sprint 0 structure as current | ADR-0019–0023 accepted but Implementação pending |
| Minimal architecture authority (4 docs) | Missing Architecture Index, layer docs, sprint validation hierarchy |
| Code placement via ADR-0024 only | Insufficient — ports, contracts, bootstrap covered by ADR-0020–0027 |

---

## 3. Added Sections

| Section | Purpose |
|---------|---------|
| **§1 Documentation Authority Hierarchy** | 7-level conflict resolution order |
| **§2 Architecture Authority** | Frozen boundary, implementation truth |
| **§3 Conflict Resolution** | Process when docs disagree |
| **§4 Architecture Ownership** | Who owns what decisions |
| **§5 Documentation Ownership** | Who updates which doc class |
| **§6 ADR Governance** | Rules + governance-critical ADR table |
| **§7 Architecture Review Workflow** | RFC → ADR → PR checklist |
| **§8 Documentation Review Workflow** | Anti-drift rules |
| **§9 Layer Ownership** | Terminology, dependency rule, layer doc owners |
| **§10 Approved Structure** | BC module, shared kernel, ports |
| **§11 Forbidden Packages** | utils + contracts explicit |
| **§12–13 Quality / Sprint Gates** | Current CI and sprint status |

---

## 4. Synchronization Matrix

| Source | GOVERNANCE v2.0 alignment |
|--------|---------------------------|
| [Constitution](00_Constitution.md) | Priority 1 in hierarchy |
| [Architecture Bible](Software_Architecture_Bible.md) | Priority 2; frozen v1.0 |
| [Architecture Index](architecture/README.md) | Cross-linked; same hierarchy; GOVERNANCE adds process |
| [ADR Registry](../adr/README.md) | 0001–0027; key ADRs in §6 |
| Layer docs | §9 ownership table; port rule ADR-0027 |
| [C4 Model](c4/README.md) | Priority 5; folder map reference |
| [ADR-0026](adr/0026-no-shared-contracts-layer.md) | §11 forbidden contracts |
| [ADR-0027](adr/0027-repository-port-placement.md) | §10 port placement |

---

## 5. Remaining Cross-Document Debt

Governance v2.0 is authoritative for **process and rules**. These **content** drifts remain in other documents (separate sync tasks):

| ID | Document | Issue |
|----|----------|-------|
| G-01 | Bible Ch. 20.1 | Still lists `shared/contracts/` in folder tree |
| G-02 | C4 §4.8 | Shared kernel diagram includes `contracts/` subpackages |
| G-03 | ADR-0024 relocation table | Still mentions `shared/contracts/` (immutable ADR — clarified by 0020/0026) |
| G-04 | Documentation freshness metadata | Not yet on all T1 docs (Documentation Freshness plan) |
| G-05 | README | Not yet full entry-point router (README Modernization plan) |

GOVERNANCE v2.0 does **not** contradict these on process; higher-priority ADRs (0020, 0026, 0027) prevail over stale Bible/C4 diagrams until synced.

---

## 6. Authority Statement

**GOVERNANCE.md v2.0 is now the authoritative document for:**

- Documentation hierarchy and conflict resolution
- Architectural and documentation change process
- Ownership and review workflows
- Forbidden packages and approved structure rules
- Quality and sprint gates

**GOVERNANCE.md is not the authoritative document for:**

- Technical platform specification (Bible)
- Individual architectural decisions (ADRs)
- Layer implementation detail (layer architecture docs)
- Current code inventory (Sprint validation)

---

## 7. Verification Checklist

- [x] `shared/contracts/` removed from approved packages
- [x] `shared/contracts/` added to forbidden list (ADR-0026)
- [x] Port placement: `domain/ports/` (ADR-0027)
- [x] Presentation Layer terminology with `api/` folder
- [x] ADR registry 0001–0027 referenced
- [x] Architecture Index linked as navigation hub
- [x] Sprint 1.4 as current implementation truth
- [x] ADR 0019–0023 noted as accepted with pending Implementação
- [x] Historical gate reports distinguished from live rules
- [x] Version bumped to 2.0 with document history

---

## 8. Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial GOVERNANCE_v2_REPORT |
