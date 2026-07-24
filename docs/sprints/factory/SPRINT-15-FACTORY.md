# Sprint 15 — Development Factory

## Metadados

| Campo        | Valor                 |
| ------------ | --------------------- |
| Sprint ID    | MEP-S15               |
| MIP Sprint   | 15                    |
| Exec Sprint  | EXEC-S6 (parte 4)     |
| Release alvo | **v2.0.0 Production** |
| Duração      | 2 semanas             |
| Gate         | **G5 Production GO**  |
| Tests target | ≥300                  |
| Owner        | VP Engineering + SRE  |

> Sprint Development Factory · [MASTER_PROGRAM](../../MASTER_PROGRAM.md) · [Kanban](KANBAN_ENTERPRISE.md)

## Objetivo

Production **runbooks**; backup PITR; **DR drill**; staging sign-off; tag **v2.0.0**; SLA 99.5% ready; **Production GO**.

## Arquitetura afetada

| Camada               | Mudança                                                   |
| -------------------- | --------------------------------------------------------- |
| Ops                  | Production deployment guide; runbooks                     |
| Infrastructure       | PostgreSQL backup + PITR; HA primary + read replica doc   |
| Validation           | SPRINT_15_VALIDATION platform report                      |
| Security             | Re-audit target ≥75                                       |
| Production Readiness | Re-audit target ≥70                                       |
| Optional             | ORION/NEXUS adapter stub (POC only)                       |
| Release              | Tag v2.0.0; CHANGELOG; IMPLEMENTATION_VERSION → Sprint 15 |

## Épicos

| ID    | Épico                        | Owner          |
| ----- | ---------------------------- | -------------- |
| E15.1 | Production runbooks          | SRE            |
| E15.2 | Backup & DR                  | SRE            |
| E15.3 | HA PostgreSQL guide          | SRE            |
| E15.4 | Platform validation sign-off | VP Engineering |
| E15.5 | Release v2.0.0               | Eng Lead       |

## Features

| ID    | Feature                                  |
| ----- | ---------------------------------------- |
| F15.1 | ADR-0039 Job orchestration (if not done) |
| F15.2 | Production deployment guide              |
| F15.3 | PostgreSQL backup + PITR runbook         |
| F15.4 | Rollback drill (<30 min KPI-O03)         |
| F15.5 | HA: primary + read replica config doc    |
| F15.6 | SPRINT_15_VALIDATION.md platform report  |
| F15.7 | Security re-audit target ≥75             |
| F15.8 | Production Readiness re-audit target ≥70 |
| F15.9 | ORION/NEXUS adapter stub (optional POC)  |

## User Stories

| ID     | Story                                            | SP  |
| ------ | ------------------------------------------------ | --- |
| US15.1 | Como CTO, assino staging sign-off para produção. | 8   |
| US15.2 | Como SRE, restauro DB em drill trimestral.       | 8   |

## Tasks

| ID    | Task                                         | P   |
| ----- | -------------------------------------------- | --- |
| T15.1 | Write production runbook                     | P0  |
| T15.2 | Configure backup automation staging          | P0  |
| T15.3 | Execute DR drill; document RPO/RTO           | P0  |
| T15.4 | Load test ATAM-PERF-001 (600 req/min target) | P0  |
| T15.5 | Pen test or security checklist external      | P0  |
| T15.6 | Staging sign-off meeting                     | P0  |
| T15.7 | Tag v2.0.0; CHANGELOG; release notes         | P0  |
| T15.8 | Update PRODUCT_VISION CS-05 status           | P1  |

## Dependências

| Upstream                   | Status      |
| -------------------------- | ----------- |
| Sprint 14 CD               | ✅ Required |
| All v1.x milestones        | ✅ Required |
| SRE assigned for drill     | ⏳          |
| CTO available for sign-off | ⏳          |

## Arquivos envolvidos

```
docs/runbooks/production-deployment.md
docs/runbooks/postgresql-backup-pitr.md
docs/runbooks/dr-drill-procedure.md
docs/runbooks/rollback-procedure.md
docs/validation/SPRINT_15_VALIDATION.md
CHANGELOG.md
docs/PRODUCT_VISION.md
tests/load/atam_perf_001.py
```

## Componentes

| Componente        | Camada               | Ação              |
| ----------------- | -------------------- | ----------------- |
| ProductionRunbook | docs/runbooks        | Create            |
| BackupAutomation  | infrastructure/ops   | Create            |
| DRDrillProcedure  | docs/runbooks        | Create            |
| LoadTestSuite     | tests/load           | Create            |
| OrionNexusStub    | adapters/orion_nexus | Create (optional) |

## DDD envolvidos

- **No domain changes** — Sprint 15 is ops/release focus
- **Validation:** full platform regression ≥300 tests
- **SLA:** availability ≥99.5% validated staging
- **DR:** RPO/RTO documented from drill

## Eventos

| Evento       | Acção Sprint 15            |
| ------------ | -------------------------- |
| All events   | Full regression under load |
| Event Health | Target ≥85                 |
| **Release**  | Tag v2.0.0; Production GO  |

## Testes

| Tipo            | Escopo                      | Gate         |
| --------------- | --------------------------- | ------------ |
| Load            | ATAM-PERF-001 (600 req/min) | Sprint close |
| DR              | Backup restore drill        | Sprint close |
| Full regression | ≥300 tests                  | CI blocking  |
| Smoke prod      | Post-release checklist      | Sprint close |
| Security        | Re-audit ≥75                | Sprint close |
| Prod readiness  | Re-audit ≥70                | Sprint close |

## Code Review

- **Tipo PR:** Release + Ops
- **Reviewers:** VP Engineering + SRE + **Security Champion**
- **Blockers:** DR drill not executed; prod readiness <70; security <75; missing runbooks

## Observabilidade

- Production monitoring runbook
- On-call escalation procedures
- SLA dashboard: availability ≥99.5%
- DR drill results documented with RPO/RTO

## Rollback

| Cenário                 | Acção                                         |
| ----------------------- | --------------------------------------------- |
| Production incident     | Rollback drill <30 min (KPI-O03)              |
| DR failure              | Escalate; manual restore procedure            |
| v2.0.0 bad tag          | Forward fix v2.0.1 — never delete public tags |
| Scope creep ORION/NEXUS | Optional POC only — not blocking              |

## Definition of Ready

- [ ] Sprint 14 DoD complete
- [ ] SRE assigned for drill
- [ ] Staging sign-off prerequisites met
- [ ] External pen test scheduled (or checklist ready)

## Definition of Done

- [ ] Tag **v2.0.0**
- [ ] Availability target validated staging (≥99.5% simulated)
- [ ] DR drill completed; RPO/RTO documented
- [ ] Production Readiness ≥70
- [ ] Security ≥75
- [ ] KPI-P01: ≥3 pilot projects ready
- [ ] **Production GO** (not pilot — full SLA)
- [ ] IMPLEMENTATION_VERSION → Sprint 15 / v2.0

## Definition of Tested

- [ ] Load: ATAM-PERF-001 (600 req/min)
- [ ] DR: backup restore drill completed
- [ ] Full regression: ≥300 tests
- [ ] Smoke prod: post-release checklist
- [ ] Global domain+application ≥85%

## Definition of Released

- [ ] `release/v2.0.0` merged to main
- [ ] Annotated tag `v2.0.0`
- [ ] Release notes + CHANGELOG
- [ ] Production deployment executed
- [ ] Architecture review: elevate to **ARCHITECTURE APPROVED** pleno
- [ ] Back-merge to develop

## Critérios para fechar a Sprint

1. Gate G5 passed (Prod readiness ≥70; Security ≥75; SLA sign-off)
2. Tag v2.0.0 on main
3. Milestone M6 complete — **Program complete**
4. CTO staging sign-off documented
5. On-call runbooks published
6. Retro + lessons learned for post-v2.0 roadmap
