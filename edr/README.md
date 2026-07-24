# Engineering Decision Records

This directory contains **Engineering Decision Records (EDRs)** for PE AI Studio.

EDRs document **engineering decisions** made during implementation — libraries, tooling, configuration, providers, CI/CD, and operational patterns. They complement [ADRs](../adr/README.md) (architectural decisions) without replacing them.

> **ADR ≠ EDR.** ADR = _what the system is_. EDR = _how we build it_ within Architecture v1.2.

**Standard:** [docs/governance/EDR_STANDARD.md](../docs/governance/EDR_STANDARD.md)  
**Template:** [docs/governance/templates/EDR_TEMPLATE.md](../docs/governance/templates/EDR_TEMPLATE.md)

## Rules

- No mandatory engineering change without an **Approved** EDR (see standard §6).
- EDR text is immutable once **Approved** — supersede with a new EDR.
- EDRs must not contradict **Accepted** ADRs.
- All EDRs link related ADRs when implementing architectural intent.

## Lifecycle

`Proposed` → `Approved` → `Implemented` | `Rejected` → `Archived`  
Also: `Deprecated` · `Superseded`

## Index

| EDR                                              | Title                                     | Type            | Sprint | Status      | ADR           |
| ------------------------------------------------ | ----------------------------------------- | --------------- | ------ | ----------- | ------------- |
| [EDR-0001](0001-adoption-opentelemetry.md)       | Adoção OpenTelemetry SDK e OTLP Exporter  | Observabilidade | S10    | Approved    | ADR-0035/0036 |
| [EDR-0002](0002-pgvector-extension.md)           | Extensão pgvector para embeddings KM      | Embeddings      | S8     | Approved    | ADR-0006      |
| [EDR-0003](0003-redis-cache-rate-limit.md)       | Redis cache e rate-limit AI Gateway       | Caching         | S11    | Approved    | ADR-0014      |
| [EDR-0004](0004-inprocess-event-bus-registry.md) | InProcessEventBus com Handler Registry    | Mensageria      | S4     | Implemented | ADR-0013      |
| [EDR-0005](0005-postgresql-github-actions-ci.md) | PostgreSQL service container GHA CI       | CI/CD           | S3     | Implemented | ADR-0028      |
| [EDR-0006](0006-openai-llm-provider.md)          | OpenAI provider LLM com retry httpx       | IA              | S7     | Approved    | ADR-0014      |
| [EDR-0007](0007-text-embedding-3-small.md)       | text-embedding-3-small default embeddings | Embeddings      | S8     | Approved    | ADR-0006      |
| [EDR-0008](0008-pyjwt-validation.md)             | PyJWT validação JWT presentation          | Segurança       | S5     | Approved    | ADR-0031      |
| [EDR-0009](0009-ruff-linter-formatter.md)        | Ruff linter e formatter unificado         | Ferramentas     | S3     | Implemented | ADR-0023      |
| [EDR-0010](0010-mutmut-mutation-testing.md)      | mutmut mutation testing domain            | Testing         | S14    | Approved    | ADR-0023      |

## Document History

| Version | Date       | Changes                                  |
| ------- | ---------- | ---------------------------------------- |
| 1.0     | 2026-07-23 | Initial EDR registry — 10 reference EDRs |
