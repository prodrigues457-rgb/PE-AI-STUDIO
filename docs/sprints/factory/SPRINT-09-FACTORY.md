# Sprint 9 — Development Factory

## Metadados

| Campo        | Valor                  |
| ------------ | ---------------------- |
| Sprint ID    | MEP-S9                 |
| MIP Sprint   | 9                      |
| Exec Sprint  | EXEC-S4 (parte 3)      |
| Release alvo | **v1.4.0 Cognition**   |
| Duração      | 2 semanas              |
| Gate         | **G3 AI E2E**          |
| Tests target | ≥240                   |
| Owner        | AI Lead + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

**Intent Engine BC**; REST **6/8**; Context Builder v1; fechar **v1.4.0 Cognition** — ingestion + intent pipeline operational.

## Arquitetura afetada

| Camada               | Mudança                                                         |
| -------------------- | --------------------------------------------------------------- |
| atlas/intent_engine/ | New BC: IntentCollection AR, DeclareIntent, DecomposeIntent UCs |
| ai_gateway/context/  | Context Builder v1 — PB snapshot ACL + basic RAG                |
| Presentation         | POST AddConstraint, POST AdvanceWorkflow endpoints              |
| ACL                  | IntentDeclaredHandler → PB IntentCollectionRef                  |
| Release              | Tag v1.4.0; AI Readiness ≥55                                    |

## Épicos

| ID   | Épico              | Owner        |
| ---- | ------------------ | ------------ |
| E9.1 | Intent Engine BC   | AI Lead      |
| E9.2 | Context Builder v1 | AI Lead      |
| E9.3 | REST 6/8           | Backend Lead |
| E9.4 | Release v1.4.0     | Eng Lead     |

## Features

| ID   | Feature                                            |
| ---- | -------------------------------------------------- |
| F9.1 | IntentCollection AR + IntentDeclared event         |
| F9.2 | DeclareIntent, DecomposeIntent UCs                 |
| F9.3 | IntentDeclaredHandler → PB IntentCollectionRef     |
| F9.4 | Context Builder: PB snapshot ACL + basic RAG       |
| F9.5 | POST AddConstraint, POST AdvanceWorkflow endpoints |
| F9.6 | Cost Optimizer v1 (studio daily cap)               |
| F9.7 | SPRINT_9_VALIDATION.md + tag v1.4.0                |

## User Stories

| ID    | Story                                                                               | SP  |
| ----- | ----------------------------------------------------------------------------------- | --- |
| US9.1 | Como arquitecto, declaro intent e recebo goals decompostos para confirmação humana. | 8   |
| US9.2 | Como platform, construo context bundle para LLM sem expor agregado completo.        | 8   |

## Tasks

| ID   | Task                                    | P   |
| ---- | --------------------------------------- | --- |
| T9.1 | IE domain per PRD-004                   | P0  |
| T9.2 | Decomposer UC → ai_gateway              | P0  |
| T9.3 | Human confirm flow for goals            | P0  |
| T9.4 | Context Builder implementation          | P0  |
| T9.5 | Routers: AddConstraint, AdvanceWorkflow | P0  |
| T9.6 | E2E intent flow test                    | P0  |
| T9.7 | AI Readiness re-audit target ≥55        | P0  |
| T9.8 | Sprint validation + release v1.4.0      | P0  |

## Dependências

| Upstream              | Status      |
| --------------------- | ----------- |
| Sprint 8 KM + Gateway | ✅ Required |
| PRD-004 signed off    | ⏳          |
| v1.3 auth             | ✅ Required |

## Arquivos envolvidos

```
src/atlas/intent_engine/domain/
src/atlas/intent_engine/application/
src/atlas/intent_engine/infrastructure/
src/ai_gateway/context/context_builder.py
src/atlas/project_brain/api/routers/constraints.py
src/atlas/project_brain/api/routers/workflow.py
src/atlas/project_brain/infrastructure/acl/intent_declared_handler.py
tests/integration/atlas/intent_engine/test_intent_e2e.py
docs/validation/SPRINT_9_VALIDATION.md
```

## Componentes

| Componente            | Camada                                 | Ação   |
| --------------------- | -------------------------------------- | ------ |
| IntentCollection      | atlas/intent_engine/domain             | Create |
| DeclareIntent         | atlas/intent_engine/application        | Create |
| DecomposeIntent       | atlas/intent_engine/application        | Create |
| ContextBuilder        | ai_gateway/context                     | Create |
| IntentDeclaredHandler | atlas/project_brain/infrastructure/acl | Create |
| CostOptimizer         | ai_gateway/application                 | Create |

## DDD envolvidos

- **Aggregate:** IntentCollection AR; IntentDeclared event
- **Aggregate:** ProjectBrain — IntentCollectionRef VO
- **Context Builder:** PB snapshot ACL + basic top-k RAG (no full aggregate exposure)
- **Human gate:** Goals require human confirm before persistence
- **Invariantes:** All AI via gateway; AuthorshipGuard under AI flows

## Eventos

| Evento             | Handler / Acção                     |
| ------------------ | ----------------------------------- |
| IntentDeclared     | PB ACL → update IntentCollectionRef |
| KnowledgeItemAdded | Context Builder input (RAG)         |
| **Target**         | E2E: ingestion + intent decompose   |
| **REST**           | 6/8 use cases exposed               |

## Testes

| Tipo        | Escopo                       | Gate         |
| ----------- | ---------------------------- | ------------ |
| E2E         | Ingestion + intent decompose | Sprint close |
| Integration | Context builder + RAG mock   | PR blocking  |
| Auth        | All 6 endpoints protected    | CI blocking  |
| **Target**  | ≥240 tests, 0 fail           | Sprint close |

## Code Review

- **Tipo PR:** Architecture + AI Feature + Release
- **Reviewers:** 1 Backend + 1 **AI Lead** + **Architecture Reviewer** (mandatory)
- **Blockers:** RAG scope creep beyond top-k v1; intent without human confirm; missing AuthorshipGuard under AI

## Observabilidade

- Log intent declare/decompose at INFO
- Log context builder assembly at DEBUG
- Log AI cost per intent operation
- Trace: request → UC → ai_gateway → response

## Rollback

| Cenário               | Acção                       |
| --------------------- | --------------------------- |
| Intent quality issues | Human confirm gate enforced |
| RAG scope creep       | Basic top-k only v1.4       |
| v1.4.0 bad tag        | Forward fix v1.4.1          |

## Definition of Ready

- [ ] Sprint 8 DoD complete
- [ ] PRD-004 signed off
- [ ] Design partner pilot scope agreed

## Definition of Done

- [ ] Tag **v1.4.0**
- [ ] 6/8 REST use cases
- [ ] All AI via gateway; AuthorshipGuard under AI flows
- [ ] ≥240 tests; KPI-P03 ready (3 docs/project)
- [ ] AI Readiness ≥55
- [ ] Pilot: document ingestion operational

## Definition of Tested

- [ ] E2E: ingestion + intent decompose
- [ ] Integration: context builder + RAG mock
- [ ] Auth: all 6 endpoints protected
- [ ] atlas/intent_engine/ ≥85%; ai_gateway/context/ ≥75%
- [ ] ≥240 tests

## Definition of Released

- [ ] `release/v1.4.0` merged to main
- [ ] Annotated tag `v1.4.0`
- [ ] Release notes + CHANGELOG
- [ ] Design partner pilot allowed
- [ ] Back-merge to develop

## Critérios para fechar a Sprint

1. Gate G3 passed (AI E2E; ingestion operational)
2. Tag on main
3. Milestone M4 complete
4. Observability prep for Sprint 10
5. Design partner pilot kickoff
