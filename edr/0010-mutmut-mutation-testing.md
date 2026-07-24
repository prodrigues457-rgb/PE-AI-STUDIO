# EDR-0010: mutmut para Mutation Testing Domain Baseline

## Metadata

| Field                | Value                                                           |
| -------------------- | --------------------------------------------------------------- |
| **EDR ID**           | EDR-0010                                                        |
| **Título**           | mutmut para Mutation Testing Domain Baseline                    |
| **Status**           | Approved                                                        |
| **Tipo**             | Testing                                                         |
| **Data**             | 2026-07-23                                                      |
| **Sprint**           | Sprint 14 (v2.0.0 prep)                                         |
| **Owner**            | Test Architect                                                  |
| **Autores**          | QA Lead                                                         |
| **Revisores**        | Tech Lead · Distinguished Engineer                              |
| **ADR relacionados** | [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) |

---

## Contexto

[TEST_MATRIX.md](../docs/testing/TEST_MATRIX.md) mandates mutation testing for domain components (C-04 target ≥90%). QG-08 transitions Advisory → Blocking at Sprint 14 nightly. Team must select mutation framework, scope, CI integration, and score thresholds.

---

## Problema

- pytest-cov alone allows weak assertions — high coverage, low confidence
- cosmic-ray vs mutmut vs mutatest — different maturity on Python 3.11
- Mutation on infrastructure/SQLAlchemy too slow and low signal
- No baseline score → QG-08 cannot block

---

## Alternativas avaliadas

| #   | Alternativa                   | Prós                                       | Contras                               | Descartada?   |
| --- | ----------------------------- | ------------------------------------------ | ------------------------------------- | ------------- |
| A   | **mutmut**                    | Fast-ish; good Python support; HTML report | Config learning curve                 | **Escolhida** |
| B   | cosmic-ray                    | Parallel                                   | Slower setup; less active             | Sim           |
| C   | mutatest                      | Simple                                     | Less features; smaller community      | Sim           |
| D   | Manual fault injection        | Full control                               | Not scalable                          | Sim           |
| E   | Skip mutation — coverage only | Zero cost                                  | QG-08 fail; TEST_MATRIX non-compliant | Sim           |

---

## Critérios de decisão

| Critério            | Peso  | Descrição                           |
| ------------------- | ----- | ----------------------------------- |
| Domain-only scope   | Alta  | `atlas/*/domain/`, `shared/domain/` |
| CI nightly feasible | Alta  | <30 min domain scope                |
| QG-08 integration   | Alta  | Score threshold enforceable         |
| Developer local run | Média | `make mutation` target              |
| Report artifact     | Média | CI upload survived mutants          |

---

## Decisão

1. Tool: **`mutmut>=2.4.0`**.
2. Scope paths:
    - `src/atlas/project_brain/domain/`
    - `src/shared/domain/`
    - Expand per BC as implemented
3. **Exclude:** `infrastructure/`, `mappers/`, `migrations/`, generated code.
4. Makefile: **`make mutation`** runs mutmut with config `pyproject.toml [tool.mutmut]`.
5. CI: **nightly cron** job — not PR blocking until baseline established; **blocking QG-08 Sprint 14+**.
6. Thresholds (QG-08):
    - `shared/domain/`: **≥85%** mutation score
    - BC `domain/`: **≥80%** (≥90% Project Brain C-04)
7. Survived mutants: **must have GitHub issue** or inline `# mutmut: disable` with justification.
8. Timeout: **10s per mutant** max; skip hung tests.

---

## Justificativa

mutmut balances speed and Python 3.11 support. Domain-only scope aligns TEST_MATRIX — mutation on SQLAlchemy adapters yields false survived mutants. Nightly avoids PR latency explosion.

---

## Trade-offs

| Ganho                    | Custo                              |
| ------------------------ | ---------------------------------- |
| True test quality signal | Nightly CI minutes ~20–30          |
| QG-08 compliance         | Developer learning mutmut workflow |
| Catch weak assertions    | Occasional flaky mutant timeout    |

---

## Riscos

| Risco                                 | Probabilidade | Impacto | Mitigação                        |
| ------------------------------------- | ------------- | ------- | -------------------------------- |
| Mutation CI timeout                   | Média         | Médio   | Narrow scope; parallel workers   |
| False survived — equivalent mutant    | Média         | Baixo   | Review survived list weekly      |
| Team bypass `# mutmut: disable` abuse | Baixa         | Médio   | Code review gate; max 5 disables |

---

## Impactos

| Área       | Impacto                                                       |
| ---------- | ------------------------------------------------------------- |
| **Código** | `pyproject.toml`, `Makefile`, `.github/workflows/nightly.yml` |
| **CI/CD**  | New nightly job                                               |
| **Equipa** | Test Architect workshop Sprint 14 Day 1                       |
| **QG-08**  | Blocking post-baseline                                        |

---

## Arquivos afetados

```
pyproject.toml  # [tool.mutmut]
Makefile  # mutation target
.github/workflows/nightly.yml
docs/testing/TEST_MATRIX.md  # C-04 mutation row
docs/governance/QUALITY_GATES_REGISTRY.md  # QG-08
```

---

## Dependências

| Dependência          | Tipo     | Estado    |
| -------------------- | -------- | --------- |
| ADR-0023 Accepted    | Blocking | Done      |
| Domain coverage ≥80% | Soft     | S14 T14.6 |
| TEST_MATRIX C-04     | Blocking | Active    |

---

## Plano de implementação

| Step | Acção                            | Owner             | Sprint    |
| ---- | -------------------------------- | ----------------- | --------- |
| 1    | mutmut config + paths            | QA                | S14 T14.6 |
| 2    | make mutation local              | Platform          | S14       |
| 3    | Nightly workflow                 | Platform          | S14       |
| 4    | Establish PB domain baseline     | QA                | S14       |
| 5    | QG-08 blocking enable            | Distinguished Eng | S14 close |
| 6    | Document survived mutant process | Test Architect    | S14       |

---

## Plano de rollback

| Cenário                   | Acção                                                | Tempo estimado  |
| ------------------------- | ---------------------------------------------------- | --------------- |
| Nightly too slow          | Reduce scope to shared/domain only                   | 1h              |
| QG-08 blocking too strict | Lower threshold 5% advisory 1 sprint                 | VP Eng approval |
| Remove mutmut             | Revert to coverage-only — **requires EDR supersede** | 1 day           |

---

## Métricas

| Métrica                      | Baseline | Target pós-implementação |
| ---------------------------- | -------- | ------------------------ |
| PB domain mutation score     | Unknown  | ≥90%                     |
| shared/domain mutation score | Unknown  | ≥85%                     |
| Nightly job duration         | N/A      | <30 min                  |
| Survived mutants open issues | N/A      | 0 un triaged >7 days     |

---

## KPIs impactados

| KPI ID                  | Impacto esperado              |
| ----------------------- | ----------------------------- |
| KPI-01                  | ↑ test quality not just count |
| KPI-12                  | ↓ defect escape rate          |
| Test Maturity scorecard | ↑ 62 → 80                     |

---

## Links

| Tipo             | URL / Path                                                                |
| ---------------- | ------------------------------------------------------------------------- |
| **ADR**          | [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md)           |
| **TEST_MATRIX**  | [TEST_MATRIX.md](../docs/testing/TEST_MATRIX.md) C-04                     |
| **QG-08**        | [QUALITY_GATES_REGISTRY.md](../docs/governance/QUALITY_GATES_REGISTRY.md) |
| **Issue**        | Sprint 14 T14.6                                                           |
| **Pull Request** | TBD — S14                                                                 |

---

## Histórico

| Data       | Autor                         | Alteração                  |
| ---------- | ----------------------------- | -------------------------- |
| 2026-07-23 | QA Lead                       | Created — Status: Proposed |
| 2026-07-23 | Tech Lead + Distinguished Eng | Approved                   |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index actualizado
