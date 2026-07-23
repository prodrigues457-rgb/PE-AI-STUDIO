# PRD-005: Design Language

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Design Language  
**Engine:** ATLAS  
**Architecture References:** Bible Ch. 13, ADR-0008  

---

## 1. Overview

Design Language is the bounded context responsible for **interpreting** architectural language — named styles, movements, and design approaches — into actionable guidance for the current project.

Design Language **interprets**. Genome **learns**. These responsibilities are architecturally independent and must never merge.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Maintain a catalog of named architectural languages and movements |
| G2 | Produce dimensional interpretations (spatial, material, lighting, etc.) for each language |
| G3 | Apply language profiles to Project Brain to inform Intent and Reasoning |
| G4 | Support office-custom language extensions via Studio Brain |
| G5 | Never learn from projects — interpret from curated knowledge only |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Architect** | Selects and applies design language to project |
| **Studio Brain** | Maintains office language catalog and custom languages |
| **Intent Engine** | Consumes language interpretations for goal decomposition |
| **Design Critic** | Uses language context for branding and aesthetic evaluation |
| **AI Assistant** | Assists interpretation generation — curated catalog is authoritative |

---

## 4. Domain Concepts

| Concept | Description |
|---------|-------------|
| DesignLanguageProfile | Named language with interpretation set |
| LanguageInterpretation | Guidance for one dimension with examples and anti-patterns |

### 4.1 Supported Languages (initial catalog)

Silent Luxury, Minimalism, Biomimicry, Jacobsen, Contemporary Retail, Exhibition Design, Hospitality, Custom

### 4.2 Interpretation Dimensions

Spatial, Material, Lighting, Composition, Experience, Construction, Brand

Each interpretation includes: Guidance (text), Examples (list), AntiPatterns (list)

---

## 5. Functional Requirements

### 5.1 Language Catalog

| ID | Requirement |
|----|-------------|
| FR-001 | System shall maintain catalog of named DesignLanguageProfiles |
| FR-002 | Each profile shall contain interpretations for all seven dimensions |
| FR-003 | Studio Brain may register Custom languages in the catalog |
| FR-004 | Catalog shall be queryable by language name and project type |

### 5.2 Language Application

| ID | Requirement |
|----|-------------|
| FR-010 | System shall apply a DesignLanguageProfile to a Project Brain |
| FR-011 | Application shall produce DesignLanguageProfileRef on Project Brain |
| FR-012 | System shall emit `DesignLanguageApplied` on application |
| FR-013 | Only one primary language may be active per project (secondary languages deferred) |

### 5.3 Interpretation

| ID | Requirement |
|----|-------------|
| FR-020 | System shall return LanguageInterpretation for a given language and dimension |
| FR-021 | Interpretations shall include guidance, positive examples, and anti-patterns |
| FR-022 | DesignLanguageInterpreter port may use AI Gateway for contextual refinement |
| FR-023 | AI refinement shall not alter the base catalog — only contextual adaptation |

### 5.4 Example: Minimalism — Spatial Dimension

| Field | Content |
|-------|---------|
| Guidance | Reduce elements to essential forms; maximize negative space; single focal point per zone |
| Examples | Uncluttered circulation, hidden storage, monochromatic palette with one accent |
| AntiPatterns | Decorative excess, multiple competing focal points, visual clutter |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Design Language shall never learn from completed projects |
| NFR-002 | Design Language shall never edit geometry or record decisions |
| NFR-003 | Catalog entries shall be versioned for traceability |
| NFR-004 | Base catalog shall be ship-able without AI — AI enhances, not required |

---

## 7. Domain Events

**Published:**
- `DesignLanguageApplied`

**Consumed:**
- None (Design Language is upstream — it informs, not reacts)

---

## 8. Inputs

| Input | Source |
|-------|--------|
| Language selection | Architect |
| Custom language definitions | Studio Brain |
| Project context (optional) | Project Brain (for contextual refinement) |

---

## 9. Outputs

| Output | Consumer |
|--------|----------|
| DesignLanguageProfileRef | Project Brain |
| LanguageInterpretations | Intent Engine, Reasoning, Design Critic |
| Applied guidance per dimension | Architect review |

---

## 10. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | Minimalism profile exists with interpretations for all seven dimensions |
| AC-002 | Architect applies Exhibition Design to Project Brain; event emitted |
| AC-003 | Intent Engine receives spatial interpretation when decomposing goals |
| AC-004 | Custom language can be registered via Studio Brain catalog |
| AC-005 | Design Language does not modify Genome principles |
| AC-006 | Anti-patterns are returned alongside guidance for each dimension |

---

## 11. Dependencies

| Dependency | PRD / ADR |
|------------|-----------|
| Project Brain | PRD-001 |
| Studio Brain | Bible Ch. 9 (catalog management) |
| Intent Engine | PRD-004 (downstream consumer) |
| AI Gateway | ADR-0014 (optional refinement) |

---

## 12. Out of Scope

- Learning office design DNA from projects (Architectural Genome)
- Geometry generation or modification
- Decision recording
- Automatic language detection from documents (future enhancement)
- Multi-language composition on single project (future enhancement)

---

## 13. First Vertical Slice (MVP)

1. Load base catalog (Minimalism, Exhibition Design, Hospitality)  
2. ApplyDesignLanguage to Project Brain  
3. GetGuidanceForDimension (language + dimension → interpretation)  
