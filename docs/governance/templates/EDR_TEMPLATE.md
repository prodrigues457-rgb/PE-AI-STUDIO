# EDR-NNNN: {Título da Decisão de Engenharia}

## Metadata

| Field                | Value                                                                                   |
| -------------------- | --------------------------------------------------------------------------------------- |
| **EDR ID**           | EDR-NNNN                                                                                |
| **Título**           | {Título conciso}                                                                        |
| **Status**           | Proposed \| Approved \| Implemented \| Deprecated \| Superseded \| Rejected \| Archived |
| **Tipo**             | {Infraestrutura \| Banco de Dados \| … — ver EDR_STANDARD §4}                           |
| **Data**             | YYYY-MM-DD                                                                              |
| **Sprint**           | Sprint N (vX.Y.Z)                                                                       |
| **Owner**            | {Nome / Role}                                                                           |
| **Autores**          | {Nome(s)}                                                                               |
| **Revisores**        | {Nome(s) — Tech Lead, Platform, Security, etc.}                                         |
| **ADR relacionados** | [ADR-XXXX](../../adr/XXXX-slug.md)                                                      |
| **Supersedes**       | EDR-NNNN (se aplicável)                                                                 |
| **Superseded by**    | EDR-NNNN (se aplicável)                                                                 |

---

## Contexto

{Situação técnica, constraints, sprint goal, estado actual do código.}

---

## Problema

{Problema concreto de engenharia a resolver — não confundir com decisão arquitectural.}

---

## Alternativas avaliadas

| #   | Alternativa | Prós | Contras | Descartada? |
| --- | ----------- | ---- | ------- | ----------- |
| A   | {Opção A}   |      |         | Sim/Não     |
| B   | {Opção B}   |      |         | Sim/Não     |
| C   | {Opção C}   |      |         | Sim/Não     |

---

## Critérios de decisão

| Critério     | Peso             | Descrição    |
| ------------ | ---------------- | ------------ |
| {Critério 1} | Alta/Média/Baixa | {Como medir} |
| {Critério 2} |                  |              |

---

## Decisão

{Decisão de engenharia adoptada — clara, testável, implementável.}

---

## Justificativa

{Porque esta opção venceu — ligada aos critérios.}

---

## Trade-offs

| Ganho     | Custo     |
| --------- | --------- |
| {Ganho 1} | {Custo 1} |

---

## Riscos

| Risco   | Probabilidade    | Impacto          | Mitigação |
| ------- | ---------------- | ---------------- | --------- |
| {Risco} | Baixa/Média/Alta | Baixo/Médio/Alto | {Acção}   |

---

## Impactos

| Área          | Impacto                |
| ------------- | ---------------------- |
| **Código**    | {paths}                |
| **CI/CD**     | {jobs}                 |
| **Operações** | {deploy, monitoring}   |
| **Equipa**    | {skills, onboarding}   |
| **Custos**    | {€/month se aplicável} |

---

## Arquivos afetados

```
{lista de paths ou padrões glob}
```

---

## Dependências

| Dependência           | Tipo          | Estado    |
| --------------------- | ------------- | --------- |
| {EDR/ADR/Issue/Infra} | Blocking/Soft | Open/Done |

---

## Plano de implementação

| Step | Acção | Owner | Sprint |
| ---- | ----- | ----- | ------ |
| 1    |       |       |        |
| 2    |       |       |        |

---

## Plano de rollback

| Cenário            | Acção                          | Tempo estimado |
| ------------------ | ------------------------------ | -------------- |
| {Falha em staging} | {Revert config / feature flag} | {X min}        |

---

## Métricas

| Métrica   | Baseline | Target pós-implementação |
| --------- | -------- | ------------------------ |
| {Métrica} | {valor}  | {valor}                  |

---

## KPIs impactados

| KPI ID | Impacto esperado          |
| ------ | ------------------------- |
| KPI-XX | {↑/↓/neutral — descrição} |

---

## Links

| Tipo             | URL / Path                         |
| ---------------- | ---------------------------------- |
| **ADR**          | [ADR-XXXX](../../adr/XXXX-slug.md) |
| **Issue**        | #{N}                               |
| **Pull Request** | #{N}                               |
| **Documentação** | {path}                             |

---

## Histórico

| Data       | Autor  | Alteração                    |
| ---------- | ------ | ---------------------------- |
| YYYY-MM-DD | {Nome} | Created — Status: Proposed   |
| YYYY-MM-DD | {Nome} | Approved                     |
| YYYY-MM-DD | {Nome} | Implemented — PR #{N} merged |

---

## Validação de encerramento

- [ ] Implementação merged em `develop`
- [ ] Testes aplicáveis verdes
- [ ] Documentação actualizada (DEVELOPMENT.md, runbooks)
- [ ] Métricas baseline capturadas
- [ ] Status → **Implemented**
- [ ] Index `edr/README.md` actualizado
