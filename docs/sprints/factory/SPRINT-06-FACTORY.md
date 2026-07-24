# Sprint 6 — Development Factory

## Metadados

| Campo        | Valor                            |
| ------------ | -------------------------------- |
| Sprint ID    | MEP-S6                           |
| MIP Sprint   | 6                                |
| Exec Sprint  | EXEC-S3 (parte 2)                |
| Release alvo | **v1.3.0 Identity**              |
| Duração      | 2 semanas                        |
| Gate         | **G2 External pilot**            |
| Tests target | ≥190                             |
| Owner        | Security Champion + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Inject `ActorId` from token; expand REST to **4/8** use cases; Human Actors scaffold; **external pilot gate**; tag **v1.3.0**.

## Arquitetura afetada

| Camada       | Mudança                                       |
| ------------ | --------------------------------------------- |
| Presentation | JWT claims → ActorId; 2 new routers           |
| Application  | RegisterDocument, RecordDecision UCs wired    |
| Domain       | HumanActor scaffold in platform/human_actors/ |
| Config       | Auth enabled by default in non-dev            |
| Release      | Tag v1.3.0; migration guide for API consumers |

## Épicos

| ID   | Épico                 | Owner             |
| ---- | --------------------- | ----------------- |
| E6.1 | Actor injection       | Security Champion |
| E6.2 | REST expansion        | Backend Lead      |
| E6.3 | Human Actors scaffold | Backend           |
| E6.4 | Release v1.3.0        | Eng Lead          |

## Features

| ID   | Feature                                          |
| ---- | ------------------------------------------------ |
| F6.1 | Remove client-supplied created_by; use token sub |
| F6.2 | POST RegisterDocument endpoint                   |
| F6.3 | POST RecordDecision endpoint                     |
| F6.4 | HumanActor entity + in-memory repo scaffold      |
| F6.5 | Auth enabled by default in non-dev               |
| F6.6 | Migration guide for API consumers                |
| F6.7 | SPRINT_6_VALIDATION.md + tag v1.3.0              |

## User Stories

| ID    | Story                                                                   | SP  |
| ----- | ----------------------------------------------------------------------- | --- |
| US6.1 | Como arquitecto autenticado, registo decisão com identidade verificada. | 8   |
| US6.2 | Como escritório piloto, acedemos API multi-user com tokens individuais. | 8   |
| US6.3 | Como security, spoofing de created_by é impossível.                     | 5   |

## Tasks

| ID   | Task                                                       | P   |
| ---- | ---------------------------------------------------------- | --- |
| T6.1 | Map JWT claims → ActorId                                   | P0  |
| T6.2 | Update CreateProjectBrainRequest — remove/limit created_by | P0  |
| T6.3 | Implement routers: RegisterDocument, RecordDecision        | P0  |
| T6.4 | platform/human_actors/domain/entities/human_actor.py       | P0  |
| T6.5 | Auth E2E tests for new endpoints                           | P0  |
| T6.6 | API breaking change notice in CHANGELOG                    | P0  |
| T6.7 | Security re-audit: target ≥60                              | P0  |
| T6.8 | Sprint validation + tag v1.3.0                             | P0  |

## Dependências

| Upstream                          | Status      |
| --------------------------------- | ----------- |
| Sprint 5 JWT middleware           | ✅ Required |
| ADR-0031/0032                     | ✅ Required |
| Pilot office identified (KPI-P01) | ⏳          |

## Arquivos envolvidos

```
src/atlas/project_brain/api/routers/documents.py
src/atlas/project_brain/api/routers/decisions.py
src/atlas/project_brain/api/schemas/*.py
src/platform/human_actors/domain/entities/human_actor.py
src/platform/human_actors/infrastructure/repositories/in_memory.py
tests/integration/atlas/project_brain/test_rest_auth_e2e.py
CHANGELOG.md
docs/validation/SPRINT_6_VALIDATION.md
```

## Componentes

| Componente             | Camada                               | Ação   |
| ---------------------- | ------------------------------------ | ------ |
| ActorIdMapper          | api/auth                             | Create |
| RegisterDocumentRouter | api/routers                          | Create |
| RecordDecisionRouter   | api/routers                          | Create |
| HumanActor             | platform/human_actors/domain         | Create |
| HumanActorRepository   | platform/human_actors/infrastructure | Create |

## DDD envolvidos

- **Aggregate:** ProjectBrain — ActorId injected from token, not request body
- **Aggregate:** HumanActor (scaffold) — platform BC
- **VOs:** ActorId from JWT sub claim
- **Invariantes:** Spoofing created_by impossible; AuthorshipGuard enforced
- **Breaking change:** Remove/limit client-supplied created_by

## Eventos

| Evento             | Acção Sprint 6                    |
| ------------------ | --------------------------------- |
| DocumentRegistered | Emitted via RegisterDocument REST |
| DecisionRecorded   | Emitted via RecordDecision REST   |
| All write events   | ActorId from verified token       |
| **Target**         | Event Health ≥75                  |

## Testes

| Tipo        | Escopo                                     | Gate         |
| ----------- | ------------------------------------------ | ------------ |
| Integration | 4 endpoints × auth matrix                  | PR blocking  |
| Unit        | New use case wiring                        | PR blocking  |
| E2E         | Create → RegisterDoc → RecordDecision flow | Sprint close |
| **Target**  | ≥190 tests, 0 fail                         | Sprint close |

## Code Review

- **Tipo PR:** Security + Feature + Breaking Change
- **Reviewers:** 1 Backend + 1 **Security Champion** + **Architecture Reviewer**
- **Blockers:** Client-supplied actor accepted; auth bypass; missing migration guide

## Observabilidade

- Log actor_id on authenticated requests at INFO
- Log auth injection failures at ERROR
- Audit trail: actor on all write operations

## Rollback

| Cenário              | Acção                        |
| -------------------- | ---------------------------- |
| Breaking API clients | Migration guide + dev tokens |
| v1.3.0 bad tag       | Forward fix v1.3.1           |
| Auth injection bug   | Hotfix; revert actor mapping |

## Definition of Ready

- [ ] Sprint 5 DoD complete
- [ ] Pilot office identified (KPI-P01)
- [ ] Breaking change communicated to stakeholders

## Definition of Done

- [ ] Tag **v1.3.0**
- [ ] 4/8 use cases on REST
- [ ] 100% endpoints require auth (except /health)
- [ ] Security Readiness ≥60
- [ ] Pilot-ready checklist signed by Architect
- [ ] IMPLEMENTATION_VERSION → Sprint 6

## Definition of Tested

- [ ] Integration: 4 endpoints × auth matrix
- [ ] E2E: Create → RegisterDoc → RecordDecision
- [ ] api/routers/ ≥85% coverage
- [ ] application/use_cases/ (4 exposed) ≥85%
- [ ] ≥190 tests

## Definition of Released

- [ ] `release/v1.3.0` merged to main
- [ ] Annotated tag `v1.3.0`
- [ ] Release notes + CHANGELOG
- [ ] External pilot **allowed** (VPN + auth)
- [ ] Back-merge to develop

## Critérios para fechar a Sprint

1. Gate G2 passed (Security ≥60; 100% auth)
2. Tag on main
3. Milestone M3 complete
4. External pilot kickoff
5. AI Gateway prep for Sprint 7
