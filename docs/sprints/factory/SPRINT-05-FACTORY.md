# Sprint 5 — Development Factory

## Metadados

| Campo        | Valor                            |
| ------------ | -------------------------------- |
| Sprint ID    | MEP-S5                           |
| MIP Sprint   | 5                                |
| Exec Sprint  | EXEC-S3 (parte 1)                |
| Release alvo | v1.3.0 (1/2)                     |
| Duração      | 2 semanas                        |
| Gate         | G2 prep                          |
| Tests target | ≥185                             |
| Owner        | Security Champion + Backend Lead |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Accept ADR-0031/0032; implement **JWT middleware**; OpenAPI security scheme — **sem** expandir REST surface além dos 2 endpoints existentes.

## Arquitetura afetada

| Camada         | Mudança                                                             |
| -------------- | ------------------------------------------------------------------- |
| Presentation   | `AuthMiddleware`, `get_current_actor()` Depends, HTTPBearer OpenAPI |
| Infrastructure | `jwt_validator.py` — validate/sign dev tokens                       |
| Domain         | **Zero** auth imports; AuthorshipGuard unchanged                    |
| ADRs           | 0031 Accepted (JWT strategy), 0032 Accepted (auth placement)        |
| Config         | `PE_AUTH_ENABLED=true` feature flag                                 |

## Épicos

| ID   | Épico               | Owner             |
| ---- | ------------------- | ----------------- |
| E5.1 | Authentication ADRs | Architect         |
| E5.2 | JWT middleware      | Security Champion |
| E5.3 | OpenAPI security    | Backend Lead      |
| E5.4 | Dev token tooling   | Backend           |

## Features

| ID   | Feature                              |
| ---- | ------------------------------------ |
| F5.1 | ADR-0031 JWT strategy                |
| F5.2 | ADR-0032 Authorization placement     |
| F5.3 | AuthMiddleware / FastAPI Depends     |
| F5.4 | Bearer scheme in OpenAPI             |
| F5.5 | CurrentActor presentation dependency |
| F5.6 | CLI/script: generate dev JWT         |
| F5.7 | Health endpoint remains public       |

## User Stories

| ID    | Story                                                                   | SP  |
| ----- | ----------------------------------------------------------------------- | --- |
| US5.1 | Como API consumer, recebo 401 sem token válido.                         | 5   |
| US5.2 | Como arquitecto, authorship (domain) separado de authentication (HTTP). | 8   |
| US5.3 | Como developer, gero token dev localmente para testes.                  | 3   |

## Tasks

| ID   | Task                                                 | P   |
| ---- | ---------------------------------------------------- | --- |
| T5.1 | ADR-0031 draft + Accept                              | P0  |
| T5.2 | ADR-0032 draft + Accept                              | P0  |
| T5.3 | presentation/auth/jwt_validator.py                   | P0  |
| T5.4 | get_current_actor() Depends                          | P0  |
| T5.5 | Protect /api/v1/project-brains/* routes              | P0  |
| T5.6 | OpenAPI HTTPBearer security scheme                   | P0  |
| T5.7 | Auth tests: 401 missing, 401 expired, 200 valid      | P0  |
| T5.8 | Verify AuthorshipGuard unchanged; AI author rejected | P0  |
| T5.9 | DEVELOPMENT.md auth section                          | P1  |

## Dependências

| Upstream                                 | Status      |
| ---------------------------------------- | ----------- |
| Sprint 4 v1.2.0                          | ✅ Required |
| ADR-0015 authorship                      | ✅ Accepted |
| v1.2.0 messaging (optional audit events) | ✅          |

## Arquivos envolvidos

```
adr/0031-jwt-strategy.md
adr/0032-authorization-placement.md
src/atlas/project_brain/api/auth/jwt_validator.py
src/atlas/project_brain/api/dependencies.py
src/atlas/project_brain/api/routers/project_brains.py
scripts/generate_dev_jwt.py
tests/integration/atlas/project_brain/test_auth_*.py
DEVELOPMENT.md
```

## Componentes

| Componente      | Camada           | Ação      |
| --------------- | ---------------- | --------- |
| JwtValidator    | api/auth         | Create    |
| AuthMiddleware  | api/middleware   | Create    |
| CurrentActor    | api/dependencies | Create    |
| AuthorshipGuard | domain/services  | Unchanged |

## DDD envolvidos

- **Aggregate:** ProjectBrain — authorship via domain ActorId, not JWT
- **VOs:** ActorId (domain); JWT claims mapped at presentation boundary
- **Ports:** None in domain for auth
- **Invariantes:** Zero `jwt`/`auth` imports in domain/application inner layers
- **Separation:** Authentication (HTTP) ≠ Authorship (domain)

## Eventos

| Evento           | Acção Sprint 5                                |
| ---------------- | --------------------------------------------- |
| All write events | Unchanged — auth does not alter event payload |
| Audit (optional) | Log auth failures at presentation layer       |
| **Dispatch**     | No change — v1.2 bus continues                |

## Testes

| Tipo        | Escopo                                        | Gate         |
| ----------- | --------------------------------------------- | ------------ |
| Integration | Auth matrix 401/403/200                       | PR blocking  |
| Unit        | JWT validator edge cases (expired, malformed) | PR blocking  |
| Regression  | AuthorshipGuard tests unchanged               | CI           |
| Contract    | import-linter: no auth in domain              | CI           |
| **Target**  | ≥185 tests, 0 fail                            | Sprint close |

## Code Review

- **Tipo PR:** Security + Feature
- **Reviewers:** 1 Backend + 1 **Security Champion** (mandatory)
- **Checklist:** [CODE_REVIEW_CHECKLIST](../../governance/templates/CODE_REVIEW_CHECKLIST.md) § auth
- **Blockers:** JWT in domain; AuthorshipGuard weakened; missing ADR

## Observabilidade

- Log auth failures at WARN (no token payload in logs)
- Log successful auth at DEBUG (actor_id only)
- Metrics: none required Sprint 5
- Correlation: optional if middleware present

## Rollback

| Cenário           | Acção                                      |
| ----------------- | ------------------------------------------ |
| Auth regression   | Feature flag `PE_AUTH_ENABLED=false`       |
| JWT library issue | Revert middleware; hotfix branch           |
| Client breakage   | Dev tokens + migration guide prep Sprint 6 |

## Definition of Ready

- [ ] v1.2.0 tagged
- [ ] JWT library selected in ADR-0031
- [ ] Sprint 4 DoD complete
- [ ] Security Champion assigned

## Definition of Done

- [ ] ADR 0031–0032 **Accepted** merged
- [ ] Middleware merged behind `PE_AUTH_ENABLED=true`
- [ ] Existing 2 endpoints return 401 without token
- [ ] Domain layer: zero jwt/auth imports
- [ ] OpenAPI shows security requirement
- [ ] Security audit partial re-run ≥45

## Definition of Tested

- [ ] Integration: auth matrix 401/403/200
- [ ] Unit: JWT validator edge cases
- [ ] Regression: AuthorshipGuard tests unchanged
- [ ] api/auth/ ≥85% coverage
- [ ] api/routers/ ≥80% coverage

## Definition of Released

**N/A** — partial release v1.3 (no tag). Release criteria deferred to Sprint 6.

## Critérios para fechar a Sprint

1. Sprint goal demo: 401 without token, 200 with dev JWT
2. All P0 tasks Done
3. DoD + DoT satisfied
4. Retro completed
5. Sprint 6 backlog groomed (actor injection + REST 4/8)
6. Security Champion sign-off
