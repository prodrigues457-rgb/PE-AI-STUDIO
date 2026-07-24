# PE AI Studio — Governance Artefacts

| Document                                                          | Purpose                                                                     |
| ----------------------------------------------------------------- | --------------------------------------------------------------------------- |
| [**ENGINEERING_OS.md**](../ENGINEERING_OS.md)                     | **Constituição da Engenharia** — valores, RACI, SLAs, checklists, dashboard |
| [**ENGINEERING_GOLDEN_RULES.md**](../ENGINEERING_GOLDEN_RULES.md) | **Carta de Princípios** — golden rules, oath, daily framework               |
| [**EDR_STANDARD.md**](EDR_STANDARD.md)                            | **Padrão oficial EDR** — decisões de engenharia (ADR ≠ EDR)                 |
| [**QUALITY_GATES_REGISTRY.md**](QUALITY_GATES_REGISTRY.md)        | **25 Quality Gates oficiais** — mandatory PR approval + pipeline            |
| [**ENGINEERING_MANUAL.md**](../ENGINEERING_MANUAL.md)             | **Manual oficial de engenharia** — fluxo completo, checklists, DoR/DoD      |
| [CODE_REVIEW_PROCESS.md](CODE_REVIEW_PROCESS.md)                  | Processo oficial de Code Review — **obrigatório para todo PR**              |
| [TESTING_STRATEGY.md](../testing/TESTING_STRATEGY.md)             | Estratégia oficial de testes — 18 tipos, pipeline, DoD                      |
| [GOVERNANCE.md](../GOVERNANCE.md)                                 | Autoridade documental, ADRs, quality gates                                  |
| [Architecture Baseline ADRs](adrs/README.md)                      | **Freeze ADRs** — ADR0001–0005 (PEAI-2026)                                  |
| [RFC Process](rfc/README.md)                                      | **Change control** — RFC0001–0004                                           |
| [Program Management (PGM)](../program/README.md)                  | **Executive tracking** — PGM01–PGM08                                        |

## Code Review Templates

| Template                | Audience | File                                                                           |
| ----------------------- | -------- | ------------------------------------------------------------------------------ |
| Pull Request            | Author   | [`.github/pull_request_template.md`](../../.github/pull_request_template.md)   |
| Checklist obrigatório   | Reviewer | [templates/CODE_REVIEW_CHECKLIST.md](templates/CODE_REVIEW_CHECKLIST.md)       |
| Review                  | Reviewer | [templates/REVIEW_TEMPLATE.md](templates/REVIEW_TEMPLATE.md)                   |
| Aprovação               | Approver | [templates/APPROVAL_TEMPLATE.md](templates/APPROVAL_TEMPLATE.md)               |
| Solicitação de Mudanças | Reviewer | [templates/REQUEST_CHANGES_TEMPLATE.md](templates/REQUEST_CHANGES_TEMPLATE.md) |

## Quick Start

1. Author: preencher PR template + self-review + `make ci`
2. Reviewer: auditar [checklist](templates/CODE_REVIEW_CHECKLIST.md)
3. Veredito: [aprovação](templates/APPROVAL_TEMPLATE.md) ou [request changes](templates/REQUEST_CHANGES_TEMPLATE.md)
4. Merge: critérios em [CODE_REVIEW_PROCESS §8](CODE_REVIEW_PROCESS.md#8-critérios-para-merge) + [Quality Gates Registry](QUALITY_GATES_REGISTRY.md#4-pipeline-de-aprovação-de-pull-request)
