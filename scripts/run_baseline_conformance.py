#!/usr/bin/env python3
"""Architecture Baseline Conformance — Release 1.0 validation gate."""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

CA_DOCS = [
    ("CA-01", "docs/architecture/COGNITIVE_ARCHITECTURE.md", "CA-PEAI-2026"),
    ("CA-02", "docs/architecture/KNOWLEDGE_GRAPH_ARCHITECTURE.md", "KGA-PEAI-2026"),
    ("CA-03", "docs/architecture/MEMORY_ARCHITECTURE.md", "MA-PEAI-2026"),
    ("CA-04", "docs/architecture/REASONING_ARCHITECTURE.md", "RA-PEAI-2026"),
    ("CA-05", "docs/architecture/MULTI_AGENT_ORCHESTRATION_ARCHITECTURE.md", "MAOA-PEAI-2026"),
    ("CA-06", "docs/architecture/PE_AI_STUDIO_OPERATING_SYSTEM.md", "PAOS-PEAI-2026"),
]

DEV_DOCS = [
    (f"DEV-{i:02d}", f"docs/development/{name}", f"DEV{i:02d}-PEAI-2026")
    for i, name in enumerate(
        [
            "MONOREPO_ARCHITECTURE.md",
            "CORE_SDK_ARCHITECTURE.md",
            "RUNTIME_ARCHITECTURE.md",
            "RHINO_PLUGIN_ARCHITECTURE.md",
            "RHINO_OBSERVER_ARCHITECTURE.md",
            "RHINO_COMMAND_ENGINE_ARCHITECTURE.md",
            "RHINO_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md",
            "GRASSHOPPER_PLATFORM_ARCHITECTURE.md",
            "GRASSHOPPER_DEFINITION_MODEL.md",
            "PARAMETRIC_SEMANTIC_GRAPH_ARCHITECTURE.md",
            "GRASSHOPPER_DEFINITION_LIFECYCLE_ARCHITECTURE.md",
            "GRASSHOPPER_EXECUTION_MODEL_ARCHITECTURE.md",
            "PARAMETRIC_COMPONENT_MODEL_ARCHITECTURE.md",
            "GRASSHOPPER_OBSERVER_ARCHITECTURE.md",
            "GRASSHOPPER_CONTEXT_SYNCHRONIZATION_ARCHITECTURE.md",
            "GRASSHOPPER_COMMAND_ENGINE_ARCHITECTURE.md",
            "GRASSHOPPER_GENERATION_ENGINE_ARCHITECTURE.md",
            "GRASSHOPPER_ANALYSIS_ENGINE_ARCHITECTURE.md",
            "GRASSHOPPER_DEBUG_ENGINE_ARCHITECTURE.md",
            "INTENT_ORCHESTRATION_ARCHITECTURE.md",
            "PLANNING_ARCHITECTURE.md",
            "TASK_EXECUTION_ARCHITECTURE.md",
            "AGENT_COORDINATION_ARCHITECTURE.md",
            "TOOL_INVOCATION_ARCHITECTURE.md",
            "MULTI_AGENT_COLLABORATION_ARCHITECTURE.md",
            "WORKFLOW_ARCHITECTURE.md",
            "SESSION_ARCHITECTURE.md",
            "CONVERSATION_ARCHITECTURE.md",
            "HUMAN_INTERACTION_ARCHITECTURE.md",
            "ARCHITECTURE_BASELINE_GOVERNANCE.md",
        ],
        start=1,
    )
]

RELEASE_DOCS = [
    "releases/v1.0/ARCHITECTURE_RELEASE.md",
    "releases/v1.0/ARCHITECTURE_INVENTORY.md",
    "releases/v1.0/DEPENDENCY_MATRIX.md",
    "releases/v1.0/PUBLIC_CONTRACT_REGISTRY.md",
    "releases/v1.0/CONFORMANCE_REPORT.md",
]

DOC_ID_PATTERN = re.compile(r"\|\s*\*\*Document ID\*\*\s*\|\s*([^|]+?)\s*\|")
SECTION_19_PATTERN = re.compile(r"^## 19\.", re.MULTILINE)
RULE_R12_PATTERN = re.compile(r"DEV\d{2}R12")


def check_doc(label: str, rel_path: str, expected_id: str | None, errors: list[str], warnings: list[str]) -> None:
    path = REPO_ROOT / rel_path
    if not path.exists():
        errors.append(f"{label}: missing file {rel_path}")
        return
    content = path.read_text(encoding="utf-8")
    if expected_id:
        match = DOC_ID_PATTERN.search(content)
        if not match:
            errors.append(f"{label}: missing Document ID in {rel_path}")
        elif match.group(1).strip() != expected_id:
            errors.append(f"{label}: Document ID mismatch in {rel_path} — expected {expected_id}, got {match.group(1).strip()}")
        if label.startswith("DEV-"):
            if not SECTION_19_PATTERN.search(content):
                warnings.append(f"{label}: missing §19 section in {rel_path}")
            if not RULE_R12_PATTERN.search(content):
                warnings.append(f"{label}: missing DEVxxR12 rule reference in {rel_path}")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for label, rel_path, doc_id in CA_DOCS + DEV_DOCS:
        check_doc(label, rel_path, doc_id, errors, warnings)

    for rel_path in RELEASE_DOCS:
        if not (REPO_ROOT / rel_path).exists():
            errors.append(f"Release artifact missing: {rel_path}")

    for dirname in ("packages", "apps", "tools/architecture-baseline"):
        if not (REPO_ROOT / dirname).exists():
            warnings.append(f"Planned directory not on disk: {dirname}/")

    planned_tests = [
        "tests/core-sdk",
        "tests/runtime",
        "tests/rhino",
        "tests/grasshopper",
        "tests/workflow",
        "tests/governance/architecture-baseline",
    ]
    present = sum(1 for p in planned_tests if (REPO_ROOT / p).exists())
    if present < len(planned_tests):
        warnings.append(
            f"Test suite readiness: {present}/{len(planned_tests)} planned DEV suite roots on disk"
        )

    total_normative = len(CA_DOCS) + len(DEV_DOCS)
    print(f"Baseline Conformance Scan — {total_normative} normative documents")
    print(f"Release artifacts: {len(RELEASE_DOCS)}")
    if warnings:
        print(f"\nWARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  ! {w}")
    if errors:
        print(f"\nERRORS ({len(errors)}):", file=sys.stderr)
        for e in errors:
            print(f"  x {e}", file=sys.stderr)
        return 1

    print("\nDocumentation baseline: PASS")
    print("Architecture Release 1.0: CERTIFIED (documentation scope)")
    if warnings:
        print(f"{len(warnings)} warning(s) — see releases/v1.0/CONFORMANCE_REPORT.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
