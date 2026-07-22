# PRD-004: Intent Engine

**Version:** 1.0  
**Status:** Active  
**Bounded Context:** Intent Engine  
**Engine:** ATLAS  
**Architecture References:** Bible Ch. 12, ADR-0007, ADR-0015  

---

## 1. Overview

The Intent Engine transforms **human objectives** into **architectural goals**. Intent is distinct from knowledge (what we know) and geometry (what form the design takes). Intent answers: "What does the client want to achieve?"

The Intent Engine sits between human actors and Reasoning & Planning, decomposing vague objectives into categorized, actionable architectural targets.

---

## 2. Goals

| # | Goal |
|---|------|
| G1 | Capture human-stated objectives as Intent entities |
| G2 | Decompose objectives into categorized Architectural Goals |
| G3 | Feed structured goals to Reasoning & Planning |
| G4 | Preserve human authorship on all intent declarations |
| G5 | Require human confirmation on AI-derived goals |
| G6 | Remain independent from knowledge storage and geometry |

---

## 3. Actors

| Actor | Interaction |
|-------|-------------|
| **Client** | May declare objectives (with Architect facilitation) |
| **Architect** | Declares intent, confirms AI-derived goals |
| **AI Assistant** | Suggests goal decomposition — never declares intent autonomously |
| **Design Language** | Informs interpretation of objectives (upstream context) |
| **Reasoning & Planning** | Consumes derived Architectural Goals |
| **Project Brain** | Stores IntentCollectionRef |

---

## 4. Domain Concepts

| Concept | Description |
|---------|-------------|
| Intent | Human-stated objective: raw text, author, timestamp, ProjectBrainId |
| ArchitecturalGoal | Decomposed target with category, description, priority, measurable criteria |

### 4.1 Goal Categories

Spatial, Circulation, Lighting, Material, Branding, VisitorExperience

---

## 5. Functional Requirements

### 5.1 Intent Declaration

| ID | Requirement |
|----|-------------|
| FR-001 | System shall allow Human Actors to declare Intent with RawObjective text |
| FR-002 | Every Intent shall require StatedBy (Human Actor) and CreatedAt timestamp |
| FR-003 | AI may suggest Intent text for human review — never declare autonomously |
| FR-004 | System shall emit `IntentDeclared` on creation |
| FR-005 | Intent shall be linked to Project Brain via IntentCollectionRef |

### 5.2 Goal Decomposition

| ID | Requirement |
|----|-------------|
| FR-010 | System shall decompose Intent into ArchitecturalGoals across six categories |
| FR-011 | Each goal shall have: GoalId, Category, Description, Priority, DerivedFromIntentId |
| FR-012 | Goals may include optional MeasurableCriteria for evaluation |
| FR-013 | Decomposition shall use IntentDecomposer port (AI implementation in infrastructure) |
| FR-014 | Decomposition shall consider Project Brain context: knowledge, constraints, design language |
| FR-015 | System shall emit `ArchitecturalGoalDerived` for each goal |

### 5.3 Human Confirmation

| ID | Requirement |
|----|-------------|
| FR-020 | AI-derived goals shall enter PendingConfirmation status |
| FR-021 | Architect must confirm, modify, or reject each pending goal |
| FR-022 | Confirmed goals shall enter Active status and become available to Reasoning |
| FR-023 | Rejected goals shall be recorded with rejection rationale |

### 5.4 Example Behavior

**Input:** "I want the stand to communicate innovation."

**Expected output (6 goals minimum):**

| Category | Example Goal |
|----------|-------------|
| Spatial | Open configuration with visible technology integration points |
| Circulation | Flow encouraging exploration and discovery |
| Lighting | Dynamic, programmable lighting suggesting progress |
| Material | Contemporary materials with visible technological elements |
| Branding | Brand integrated into spatial experience, not applied as graphics |
| Visitor Experience | Interactive moments demonstrating innovation physically |

---

## 6. Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-001 | Intent Engine shall not store document knowledge — reads context only |
| NFR-002 | IntentDecomposer shall call AI Gateway — not domain layer |
| NFR-003 | Goal decomposition shall complete within 30 seconds (AI-dependent) |
| NFR-004 | Intent and Goals shall be persistable via IntentRepository port |

---

## 7. Domain Events

**Published:**
- `IntentDeclared`
- `ArchitecturalGoalDerived`
- `ArchitecturalGoalConfirmed`
- `ArchitecturalGoalRejected`

**Consumed:**
- `DesignLanguageApplied` — update decomposition context
- `KnowledgeItemAdded` — refresh context for re-decomposition if requested

---

## 8. Inputs

| Input | Source |
|-------|--------|
| Human objective (raw text) | Client or Architect |
| Project knowledge context | Knowledge Model (via Project Brain) |
| Applied design language | Design Language (PRD-005) |
| Constraints | Project Brain |
| Brand information | Project Brain |

---

## 9. Outputs

| Output | Consumer |
|--------|----------|
| Intent entity | Project Brain |
| Architectural Goals (confirmed) | Reasoning & Planning, Design Critic |
| Pending goals queue | Architect review UI/API |

---

## 10. Acceptance Criteria

| # | Criterion |
|---|-----------|
| AC-001 | Architect declares Intent; IntentDeclared event emitted with human author |
| AC-002 | AI cannot declare Intent — attempt rejected |
| AC-003 | Objective decomposes into goals across all six categories |
| AC-004 | AI-derived goals require human confirmation before becoming Active |
| AC-005 | Confirmed goals appear on Project Brain IntentCollectionRef |
| AC-006 | Goals are advisory — not automatically promoted to Constraints |
| AC-007 | Design Language context influences goal descriptions when applied |

---

## 11. Dependencies

| Dependency | PRD |
|------------|-----|
| Project Brain | PRD-001 |
| Knowledge Model | PRD-002 (read context) |
| Design Language | PRD-005 (interpretation context) |
| Human Actors | ADR-0015 |
| AI Gateway | ADR-0014 |

---

## 12. Out of Scope

- Decision recording (PRD-001)
- Constraint extraction (PRD-002)
- Design evaluation against goals (PRD-006)
- Parametric strategy generation (ORION — future PRD)
- Automatic intent inference from documents without human declaration

---

## 13. First Vertical Slice (MVP)

1. DeclareIntent (human author required)  
2. DeriveArchitecturalGoals (AI-assisted via IntentDecomposer)  
3. ConfirmArchitecturalGoal (human confirmation)  
4. GetIntentForProjectBrain  
