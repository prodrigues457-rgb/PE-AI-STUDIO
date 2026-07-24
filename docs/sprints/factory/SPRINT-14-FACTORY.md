# Sprint 14 — Development Factory

## Metadados

| Campo        | Valor                    |
| ------------ | ------------------------ |
| Sprint ID    | MEP-S14                  |
| MIP Sprint   | 14                       |
| Exec Sprint  | EXEC-S6 (parte 3)        |
| Release alvo | v2.0.0 (3/4)             |
| Duração      | 2 semanas                |
| Gate         | G5 prep                  |
| Tests target | ≥290                     |
| Owner        | Platform/SRE + Architect |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

`src/bootstrap/` unified config; **architecture tests blocking CI**; **CD pipeline staging**; quality gates Phase 3–4.

## Arquitetura afetada

| Camada                 | Mudança                                                                             |
| ---------------------- | ----------------------------------------------------------------------------------- |
| src/bootstrap/         | Composition root; YAML config replaces env-only                                     |
| tests/architecture/    | Layer imports, port placement, ADR compliance                                       |
| CI/CD                  | GitHub Actions deploy staging workflow                                              |
| Quality                | Coverage thresholds blocking (domain ≥85%); docs-check blocking; pip-audit blocking |
| platform/studio_brain/ | Firm aggregate scaffold                                                             |
| ADRs                   | 0022/0023 implementation; 0038 deploy topology                                      |

## Épicos

| ID    | Épico                         | Owner        |
| ----- | ----------------------------- | ------------ |
| E14.1 | Bootstrap & config (ADR-0022) | Architect    |
| E14.2 | Architecture tests (ADR-0023) | Architect    |
| E14.3 | CD pipeline                   | Platform/SRE |
| E14.4 | Quality gates Phase 3–4       | Platform/SRE |

## Features

| ID    | Feature                                       |
| ----- | --------------------------------------------- |
| F14.1 | src/bootstrap/ composition root               |
| F14.2 | YAML config replaces env-only interim         |
| F14.3 | tests/architecture/ suite                     |
| F14.4 | GitHub Actions deploy staging workflow        |
| F14.5 | Coverage thresholds blocking CI (domain ≥85%) |
| F14.6 | docs-check blocking (not warn-only)           |
| F14.7 | pip-audit blocking                            |
| F14.8 | Studio Brain firm aggregate scaffold          |

## User Stories

| ID     | Story                                               | SP  |
| ------ | --------------------------------------------------- | --- |
| US14.1 | Como SRE, deploy staging via pipeline automatizado. | 8   |
| US14.2 | Como arquitecto, CI bloqueia violações de camada.   | 8   |

## Tasks

| ID    | Task                                               | P   |
| ----- | -------------------------------------------------- | --- |
| T14.1 | ADR-0022 implementation Accept (if not superseded) | P0  |
| T14.2 | ADR-0023 architecture tests Accept                 | P0  |
| T14.3 | Bootstrap module + config loader                   | P0  |
| T14.4 | Arch tests: layer imports, port placement          | P0  |
| T14.5 | CD: build image → push → deploy staging            | P0  |
| T14.6 | Raise coverage fail_under in pyproject             | P0  |
| T14.7 | CI: docs-check required                            | P0  |
| T14.8 | ADR-0038 deploy topology                           | P0  |

## Dependências

| Upstream                                 | Status      |
| ---------------------------------------- | ----------- |
| Sprint 13 full API                       | ✅ Required |
| Sprint 10 Dockerfile                     | ✅ Required |
| Staging K8s/VM target defined (ADR-0038) | ⏳          |

## Arquivos envolvidos

```
src/bootstrap/__init__.py
src/bootstrap/config_loader.py
config/staging.yaml
tests/architecture/test_layer_imports.py
tests/architecture/test_port_placement.py
.github/workflows/deploy-staging.yml
pyproject.toml
src/platform/studio_brain/domain/
adr/0038-deploy-topology.md
```

## Componentes

| Componente            | Camada                       | Ação   |
| --------------------- | ---------------------------- | ------ |
| Bootstrap             | src/bootstrap                | Create |
| ConfigLoader          | src/bootstrap                | Create |
| ArchitectureTests     | tests/architecture           | Create |
| DeployStagingWorkflow | .github/workflows            | Create |
| StudioBrainScaffold   | platform/studio_brain/domain | Create |

## DDD envolvidos

- **Bootstrap:** composition root — wires all BCs
- **Arch tests:** enforce layer imports, port placement per ADR-0023
- **Studio Brain:** firm aggregate scaffold (platform BC)
- **Coverage:** global domain+application ≥85% blocking

## Eventos

| Evento     | Acção Sprint 14                          |
| ---------- | ---------------------------------------- |
| All events | Arch tests verify handler placement      |
| **CI**     | Architecture tests block PR on violation |
| **CD**     | Staging deploy automated post-merge      |

## Testes

| Tipo         | Escopo                         | Gate            |
| ------------ | ------------------------------ | --------------- |
| Architecture | Layer rules, ADR compliance    | **CI blocking** |
| Smoke        | Post-deploy staging health     | Sprint close    |
| Regression   | ≥290 tests                     | CI blocking     |
| **Target**   | Global domain+application ≥85% | Sprint close    |

## Code Review

- **Tipo PR:** Platform + Architecture
- **Reviewers:** 1 Backend + **Architecture Reviewer** (mandatory) + **Platform/SRE**
- **Blockers:** Arch test violations; docs-check warn-only; coverage below threshold

## Observabilidade

- CD pipeline logs and deployment status
- Post-deploy smoke: /health/live + /health/ready
- Arch test failure reports in CI

## Rollback

| Cenário                  | Acção                                    |
| ------------------------ | ---------------------------------------- |
| Bad staging deploy       | Rollback to previous image tag           |
| Arch test false positive | Fix test or ADR exception                |
| Coverage gate too strict | Adjust threshold with Architect approval |

## Definition of Ready

- [ ] Sprint 13 DoD complete
- [ ] Staging K8s/VM target defined (ADR-0038)
- [ ] CD secrets configured in GitHub Actions

## Definition of Done

- [ ] Staging deploy via CI green
- [ ] Architecture tests block PR on violation
- [ ] Coverage gate enforced (domain ≥85%)
- [ ] docs-check blocking (not warn-only)
- [ ] pip-audit blocking
- [ ] CD pipeline operational

## Definition of Tested

- [ ] Architecture: layer rules, ADR compliance — CI blocking
- [ ] Smoke: post-deploy staging health
- [ ] Global domain+application ≥85%
- [ ] ≥290 tests

## Definition of Released

**N/A** — partial release v2.0 (no tag). Release criteria deferred to Sprint 15.

## Critérios para fechar a Sprint

1. Sprint goal demo: CI blocks arch violation; staging deploy automated
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 15 backlog groomed (DR + runbooks + v2.0 tag)
6. Architect + SRE sign-off on CD pipeline
