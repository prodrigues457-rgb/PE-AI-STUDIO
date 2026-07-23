# Product Requirement Documents (PRDs)

Product Requirement Documents define **what** each bounded context must deliver. They derive from the [Software Architecture Bible](../Software_Architecture_Bible.md) and are constrained by the [Constitution](../00_Constitution.md) and [ADRs](../../adr/README.md).

## Rules

- Every bounded context has its own PRD.
- PRDs describe behavior and acceptance criteria — not implementation code.
- PRD changes that alter architectural boundaries require ADR approval.
- Deprecated PRDs are superseded, not deleted silently.

## Index

| PRD | Bounded Context | Engine / Layer | Status |
|-----|-----------------|----------------|--------|
| [PRD-001](PRD_001_Project_Brain.md) | Project Brain | ATLAS | Active |
| [PRD-002](PRD_002_Knowledge_Model.md) | Knowledge Model | ATLAS | Active |
| [PRD-003](PRD_003_Knowledge_Repository.md) | Knowledge Repository | Platform / Studio Brain | Active |
| [PRD-004](PRD_004_Intent_Engine.md) | Intent Engine | ATLAS | Active |
| [PRD-005](PRD_005_Design_Language.md) | Design Language | ATLAS | Active |
| [PRD-006](PRD_006_Design_Critic.md) | Design Critic | Design Critic | Active |
| [PRD-007](PRD_007_Workflow.md) | Workflow Orchestration | Platform | Active |
| [PRD-008](PRD_008_Execution_Adapter.md) | Execution Adapters | NEXUS / ORION | Active |

## Deprecated

| PRD | Superseded by |
|-----|---------------|
| PRD_001_Project_Mind.md | [PRD-001 Project Brain](PRD_001_Project_Brain.md) |

## Document History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-07-22 | Initial PRD set aligned with Architecture Bible v1.0 |
