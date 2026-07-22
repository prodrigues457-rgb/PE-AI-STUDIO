#!/usr/bin/env python3
"""Run import-linter with src/ on sys.path before stdlib (platform shadowing fix)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

_platform = sys.modules.get("platform")
if _platform is not None:
    module_file = getattr(_platform, "__file__", None)
    if module_file is not None and "src/platform" not in module_file.replace("\\", "/"):
        del sys.modules["platform"]

from importlinter.cli import lint_imports_command

if __name__ == "__main__":
    lint_imports_command.main(prog_name="lint-imports")
