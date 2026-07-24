# Testing — PE AI Studio

| Document                                       | Description                                                          |
| ---------------------------------------------- | -------------------------------------------------------------------- |
| [**TESTING_STRATEGY.md**](TESTING_STRATEGY.md) | **Estratégia oficial** — 18 tipos de teste, pipeline, cobertura, DoD |
| [**TEST_MATRIX.md**](TEST_MATRIX.md)           | **Matriz definitiva** — 40 componentes × tipos de teste              |

## Quick reference

```bash
make test              # default suite (173+ tests)
make test-cov          # with coverage report (when target added)
make ci                # lint + mypy + test + import-lint
pytest -m postgres     # PostgreSQL integration (DATABASE_URL required)
```

## Test types (index)

1. [Unit Tests](TESTING_STRATEGY.md#61-unit-tests)
2. [Integration Tests](TESTING_STRATEGY.md#62-integration-tests)
3. [Architecture Tests](TESTING_STRATEGY.md#63-architecture-tests)
4. [Mutation Tests](TESTING_STRATEGY.md#64-mutation-tests)
5. [Property Tests](TESTING_STRATEGY.md#65-property-tests)
6. [Contract Tests](TESTING_STRATEGY.md#66-contract-tests)
7. [API Tests](TESTING_STRATEGY.md#67-api-tests)
8. [Performance Tests](TESTING_STRATEGY.md#68-performance-tests)
9. [Load Tests](TESTING_STRATEGY.md#69-load-tests)
10. [Stress Tests](TESTING_STRATEGY.md#610-stress-tests)
11. [Snapshot Tests](TESTING_STRATEGY.md#611-snapshot-tests)
12. [Golden Master](TESTING_STRATEGY.md#612-golden-master)
13. [End-to-End](TESTING_STRATEGY.md#613-end-to-end-e2e)
14. [Security Tests](TESTING_STRATEGY.md#614-security-tests)
15. [AI Tests](TESTING_STRATEGY.md#615-ai-tests)
16. [Prompt Tests](TESTING_STRATEGY.md#616-prompt-tests)
17. [RAG Tests](TESTING_STRATEGY.md#617-rag-tests)
18. [Observability Tests](TESTING_STRATEGY.md#618-observability-tests)

## Related

- [Code Review Process](../governance/CODE_REVIEW_PROCESS.md)
- [Architecture Quality Gates](../ARCHITECTURE_QUALITY_GATES.md)
- [DEVELOPMENT.md](../../DEVELOPMENT.md)
