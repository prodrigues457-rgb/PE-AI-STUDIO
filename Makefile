.PHONY: help install install-dev lint format typecheck test import-lint ci pre-commit clean tree

help:
	@echo "PE AI Studio — development commands"
	@echo "  make install       Install package"
	@echo "  make install-dev   Install package + dev dependencies"
	@echo "  make lint          Run Ruff linter"
	@echo "  make format        Run Ruff formatter"
	@echo "  make typecheck     Run MyPy"
	@echo "  make test          Run pytest"
	@echo "  make import-lint   Run import-linter contracts"
	@echo "  make ci            Run full CI suite locally"
	@echo "  make pre-commit    Install pre-commit hooks"
	@echo "  make clean         Remove build and cache artifacts"
	@echo "  make tree          Show src/ directory tree"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"

lint:
	ruff check src tests

format:
	ruff format src tests

typecheck:
	mypy

test:
	pytest

import-lint:
	python scripts/run_import_linter.py

ci: lint typecheck test import-lint

pre-commit:
	pre-commit install

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage dist build *.egg-info
	find src tests -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true

tree:
	find src -type d | sort
