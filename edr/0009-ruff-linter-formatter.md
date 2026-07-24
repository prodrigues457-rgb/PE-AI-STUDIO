# EDR-0009: Ruff como Linter e Formatter Unificado

## Metadata

| Field                | Value                                                           |
| -------------------- | --------------------------------------------------------------- |
| **EDR ID**           | EDR-0009                                                        |
| **Título**           | Ruff como Linter e Formatter Unificado                          |
| **Status**           | Implemented                                                     |
| **Tipo**             | Ferramentas                                                     |
| **Data**             | 2026-07-23                                                      |
| **Sprint**           | Sprint 3 (v1.2.0 prep)                                          |
| **Owner**            | Distinguished Engineer                                          |
| **Autores**          | Platform Engineer                                               |
| **Revisores**        | Tech Lead                                                       |
| **ADR relacionados** | [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) |

---

## Contexto

[ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) mandates developer tooling standardization. Repository historically could use flake8 + black + isort — multiple tools increase CI time and config drift. Sprint 3 engineering hardening consolidates lint/format.

Current state: **`ruff`** already in `make ci` — this EDR formalizes the decision and config lock.

---

## Problema

- Multiple formatters cause PR noise and developer confusion
- CI QG-21/QG-22 need single source of truth
- Pre-commit hooks must match CI exactly
- New engineers need one command: `make format` / `make lint`

---

## Alternativas avaliadas

| #   | Alternativa            | Prós                          | Contras                               | Descartada?   |
| --- | ---------------------- | ----------------------------- | ------------------------------------- | ------------- |
| A   | **Ruff lint + format** | 10–100× faster; single config | Not 100% black identical (acceptable) | **Escolhida** |
| B   | black + isort + flake8 | Familiar                      | 3 tools; slow CI                      | Sim           |
| C   | pylint only            | Deep analysis                 | Slow; noisy; not formatter            | Sim           |
| D   | autopep8               | Stdlib                        | Incomplete; unmaintained style        | Sim           |
| E   | biome (JS-style)       | Fast                          | Python support immature               | Sim           |

---

## Critérios de decisão

| Critério            | Peso  | Descrição                    |
| ------------------- | ----- | ---------------------------- |
| CI speed            | Alta  | <30s lint+format             |
| Single config file  | Alta  | pyproject.toml `[tool.ruff]` |
| QG-21/22 compliance | Alta  | Blocking PR                  |
| black compatibility | Média | line-length 88               |
| mypy coexistence    | Alta  | No conflict                  |

---

## Decisão

1. **Ruff** `>=0.4.0` as **sole** linter and formatter — remove flake8/black/isort if present.
2. Config in **`pyproject.toml`** section `[tool.ruff]` and `[tool.ruff.format]`.
3. Line length: **88** (black compatible).
4. Target: **`py311`**.
5. Select rules: **`E`, `F`, `I`, `UP`, `B`, `SIM`** — extend incrementally via PR.
6. Makefile targets: **`make lint`** → `ruff check .`; **`make format`** → `ruff format .`; **`make ci`** includes both.
7. CI: QG-21 `ruff check` blocking; QG-22 `ruff format --check` blocking.
8. Pre-commit hook: `ruff check --fix` + `ruff format` via `.pre-commit-config.yaml`.

---

## Justificativa

Ruff already proven in repo CI. Consolidation reduces cognitive load and CI minutes. ADR-0023 tooling mandate satisfied with one dependency.

---

## Trade-offs

| Ganho                  | Custo                               |
| ---------------------- | ----------------------------------- |
| Faster CI (~60s saved) | Minor format diff vs black pedantic |
| One tool to learn      | Team retrain from black habits      |
| Unified config         | Ruff version pin upgrades needed    |

---

## Riscos

| Risco                     | Probabilidade | Impacto | Mitigação                   |
| ------------------------- | ------------- | ------- | --------------------------- |
| Ruff breaking rule change | Média         | Baixo   | Pin version; renovate PR    |
| False positive new rule   | Média         | Baixo   | Per-rule ignore with ticket |
| Pre-commit/CI drift       | Baixa         | Médio   | Same ruff version both      |

---

## Impactos

| Área       | Impacto                                                                             |
| ---------- | ----------------------------------------------------------------------------------- |
| **Código** | `pyproject.toml`, `Makefile`, `.pre-commit-config.yaml`, `.github/workflows/ci.yml` |
| **CI/CD**  | QG-21/22 unchanged commands                                                         |
| **Equipa** | DEVELOPMENT.md update                                                               |

---

## Arquivos afetados

```
pyproject.toml
Makefile
.pre-commit-config.yaml
.github/workflows/ci.yml
DEVELOPMENT.md
docs/governance/QUALITY_GATES_REGISTRY.md  # QG-21/22 reference
```

---

## Dependências

| Dependência       | Tipo     | Estado |
| ----------------- | -------- | ------ |
| ADR-0023 Accepted | Blocking | Done   |
| QG-21/22 active   | Blocking | Done   |

---

## Plano de implementação

| Step | Acção                      | Owner             | Sprint   |
| ---- | -------------------------- | ----------------- | -------- |
| 1    | Lock ruff config pyproject | Platform          | S3       |
| 2    | Remove legacy tools if any | Platform          | S3       |
| 3    | Pre-commit sync            | Platform          | S3       |
| 4    | DEVELOPMENT.md             | Platform          | S3 T3.10 |
| 5    | Document in QG Registry    | Distinguished Eng | S3       |

---

## Plano de rollback

| Cenário           | Acção                         | Tempo estimado |
| ----------------- | ----------------------------- | -------------- |
| Ruff critical bug | Pin previous patch version    | 15 min         |
| Revert to black   | New EDR required — not silent | 1 day          |

---

## Métricas

| Métrica             | Baseline | Target pós-implementação |
| ------------------- | -------- | ------------------------ |
| Lint+format CI time | ~45s     | <20s                     |
| QG-21/22 pass rate  | 100%     | 100%                     |
| Pre-commit adoption | ~50%     | ≥90% team                |

---

## KPIs impactados

| KPI ID | Impacto esperado       |
| ------ | ---------------------- |
| KPI-02 | ↑ CI pass rate / speed |
| KPI-10 | ↑ developer velocity   |
| KPI-12 | Neutral                |

---

## Links

| Tipo             | URL / Path                                                      |
| ---------------- | --------------------------------------------------------------- |
| **ADR**          | [ADR-0023](../adr/0023-developer-tooling-architecture-tests.md) |
| **Issue**        | Sprint 3 E3.6                                                   |
| **Pull Request** | Merged — baseline repo                                          |
| **Documentação** | [DEVELOPMENT.md](../DEVELOPMENT.md)                             |

---

## Histórico

| Data       | Autor                  | Alteração                                   |
| ---------- | ---------------------- | ------------------------------------------- |
| 2026-07-15 | Platform Engineer      | Created — Status: Proposed                  |
| 2026-07-16 | Tech Lead              | Approved                                    |
| 2026-07-23 | Distinguished Engineer | Implemented — retroactive EDR documentation |

---

## Validação de encerramento

- [x] Implementação merged em `develop`
- [x] Testes aplicáveis verdes
- [x] Documentação actualizada
- [x] Métricas baseline capturadas
- [x] Status → **Implemented**
- [x] Index actualizado
