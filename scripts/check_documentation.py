#!/usr/bin/env python3
"""Documentation Gate — Phase 1 validation for PE AI Studio."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "docs" / "DOCUMENTATION_MANIFEST.yaml"

METADATA_SECTION = "## Document Metadata"
FIELD_PATTERN = re.compile(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|")
ADR_ID_PATTERN = re.compile(r"ADR-(\d{4})")
ADR_FILE_PATTERN = re.compile(r"adr/(\d{4})-")
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
IMPLEMENTATION_VERSION_PATTERN = re.compile(
    r"\|\s*\*\*Implementation Version\*\*\s*\|\s*(.+?)\s*\|"
)


@dataclass
class Manifest:
    tier1: list[str] = field(default_factory=list)
    drift_watch: list[str] = field(default_factory=list)
    required_fields: list[str] = field(default_factory=list)
    valid_statuses: list[str] = field(default_factory=list)
    stale_patterns: list[tuple[str, str]] = field(default_factory=list)
    obsolete_sprint_patterns: list[tuple[str, str]] = field(default_factory=list)
    implementation_version_file: str = "docs/IMPLEMENTATION_VERSION.md"
    adr_index: str = "adr/README.md"
    adr_directory: str = "adr"


def load_manifest(path: Path) -> Manifest:
    manifest = Manifest()
    current_list: str | None = None
    current_pattern_block: str | None = None
    pending_pattern: str | None = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        if line.endswith(":") and not line.startswith("-"):
            key = line[:-1]
            if key == "tier1":
                current_list = "tier1"
            elif key == "drift_watch":
                current_list = "drift_watch"
            elif key == "required_metadata_fields":
                current_list = "required_fields"
            elif key == "valid_statuses":
                current_list = "valid_statuses"
            elif key == "stale_implementation_patterns":
                current_list = "stale_patterns"
                current_pattern_block = "stale"
            elif key == "obsolete_sprint_patterns":
                current_list = "obsolete_sprint_patterns"
                current_pattern_block = "obsolete"
            else:
                current_list = None
                current_pattern_block = None
                if key == "implementation_version_file":
                    manifest.implementation_version_file = raw_line.split(":", 1)[1].strip()
                elif key == "adr_index":
                    manifest.adr_index = raw_line.split(":", 1)[1].strip()
                elif key == "adr_directory":
                    manifest.adr_directory = raw_line.split(":", 1)[1].strip()
            continue

        if line.startswith("- ") and current_list and not line.startswith("- pattern:") and not line.startswith("- message:"):
            value = line[2:].strip()
            if current_list == "tier1":
                manifest.tier1.append(value)
            elif current_list == "drift_watch":
                manifest.drift_watch.append(value)
            elif current_list == "required_fields":
                manifest.required_fields.append(value)
            elif current_list == "valid_statuses":
                manifest.valid_statuses.append(value)
            continue

        if current_pattern_block and (line.startswith("pattern:") or line.startswith("- pattern:")):
            pat_line = line.lstrip("- ").strip()
            pending_pattern = pat_line.split(":", 1)[1].strip().strip('"')
            continue
        if current_pattern_block and (line.startswith("message:") or line.startswith("- message:")) and pending_pattern:
            msg_line = line.lstrip("- ").strip()
            message = msg_line.split(":", 1)[1].strip().strip('"')
            if current_pattern_block == "stale":
                manifest.stale_patterns.append((pending_pattern, message))
            else:
                manifest.obsolete_sprint_patterns.append((pending_pattern, message))
            pending_pattern = None

    if not manifest.required_fields:
        manifest.required_fields = [
            "Version", "Status", "Architecture Version", "Implementation Version",
            "Related Sprint", "Related ADRs", "Owner", "Last Reviewed",
        ]
    if not manifest.valid_statuses:
        manifest.valid_statuses = ["Active", "Approved", "Historical", "Superseded", "Draft"]
    return manifest


def parse_metadata(content: str) -> dict[str, str]:
    if METADATA_SECTION not in content:
        return {}
    section = content.split(METADATA_SECTION, 1)[1]
    lines: list[str] = []
    for line in section.splitlines():
        stripped = line.strip()
        if stripped == "---" or (stripped.startswith("## ") and lines):
            break
        lines.append(line)
    fields: dict[str, str] = {}
    for line in lines:
        match = FIELD_PATTERN.match(line.strip())
        if match:
            fields[match.group(1).strip()] = match.group(2).strip()
    return fields


def read_implementation_version(manifest: Manifest) -> str:
    path = REPO_ROOT / manifest.implementation_version_file
    text = path.read_text(encoding="utf-8")
    match = IMPLEMENTATION_VERSION_PATTERN.search(text)
    if not match:
        raise ValueError(f"Could not parse Implementation Version from {path}")
    return match.group(1).strip()


def read_indexed_adrs(manifest: Manifest) -> set[str]:
    path = REPO_ROOT / manifest.adr_index
    ids: set[str] = set()
    for match in ADR_ID_PATTERN.finditer(path.read_text(encoding="utf-8")):
        ids.add(match.group(1))
    return ids


def adr_file_exists(adr_id: str, manifest: Manifest) -> bool:
    adr_dir = REPO_ROOT / manifest.adr_directory
    prefix = f"{int(adr_id):04d}-"
    return any(p.name.startswith(prefix) for p in adr_dir.glob("*.md"))


def resolve_link(doc_path: Path, target: str) -> Path | None:
    target = target.split("#", 1)[0].strip()
    if not target or target.startswith(("http://", "https://", "mailto:")):
        return None
    if target.startswith("/"):
        resolved = REPO_ROOT / target.lstrip("/")
    else:
        resolved = (doc_path.parent / target).resolve()
    return resolved


def check_links(doc_path: Path, content: str, errors: list[str]) -> None:
    for match in LINK_PATTERN.finditer(content):
        target = match.group(1)
        resolved = resolve_link(doc_path, target)
        if resolved is None:
            continue
        if not resolved.exists():
            errors.append(f"{doc_path.relative_to(REPO_ROOT)}: broken link -> {target}")


def check_stale_patterns(doc_path: Path, content: str, patterns: list[tuple[str, str]], warnings: list[str], *, label: str) -> None:
    for pattern, message in patterns:
        if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
            warnings.append(f"{doc_path.relative_to(REPO_ROOT)} [{label}]: {message} (pattern: {pattern})")


def validate_tier1_doc(rel_path: str, manifest: Manifest, registry_version: str, indexed_adrs: set[str], errors: list[str], warnings: list[str]) -> None:
    path = REPO_ROOT / rel_path
    if not path.exists():
        errors.append(f"Missing tier-1 document: {rel_path}")
        return
    content = path.read_text(encoding="utf-8")
    metadata = parse_metadata(content)
    if not metadata:
        errors.append(f"{rel_path}: missing '{METADATA_SECTION}' block")
        return
    for field_name in manifest.required_fields:
        if field_name not in metadata or not metadata[field_name]:
            errors.append(f"{rel_path}: missing metadata field '{field_name}'")
    status = metadata.get("Status", "")
    if status and status not in manifest.valid_statuses:
        errors.append(f"{rel_path}: invalid Status '{status}'")
    if status == "Active":
        impl_version = metadata.get("Implementation Version", "")
        if impl_version and impl_version != registry_version:
            errors.append(f"{rel_path}: Implementation Version '{impl_version}' != registry '{registry_version}'")
    related = metadata.get("Related ADRs", "")
    for adr_id in ADR_ID_PATTERN.findall(related):
        if adr_id not in indexed_adrs:
            warnings.append(f"{rel_path}: ADR-{adr_id} not found in adr/README.md index")
        if not adr_file_exists(adr_id, manifest):
            errors.append(f"{rel_path}: missing ADR file for ADR-{adr_id}")
    for adr_match in ADR_FILE_PATTERN.finditer(content):
        adr_num = adr_match.group(1)
        if not adr_file_exists(adr_num, manifest):
            errors.append(f"{rel_path}: broken ADR link reference ADR-{adr_num}")
    check_links(path, content, errors)
    if status == "Active":
        check_stale_patterns(path, content, manifest.stale_patterns, warnings, label="stale")
        check_stale_patterns(path, content, manifest.obsolete_sprint_patterns, warnings, label="obsolete sprint")


def main() -> int:
    parser = argparse.ArgumentParser(description="PE AI Studio Documentation Gate (Phase 1)")
    parser.add_argument("--warn-only", action="store_true", help="Exit 0 even when errors exist")
    args = parser.parse_args()
    if not MANIFEST_PATH.exists():
        print(f"ERROR: manifest not found: {MANIFEST_PATH}", file=sys.stderr)
        return 1
    manifest = load_manifest(MANIFEST_PATH)
    errors: list[str] = []
    warnings: list[str] = []
    try:
        registry_version = read_implementation_version(manifest)
    except ValueError as exc:
        errors.append(str(exc))
        registry_version = ""
    indexed_adrs = read_indexed_adrs(manifest) if (REPO_ROOT / manifest.adr_index).exists() else set()
    for rel_path in manifest.tier1:
        validate_tier1_doc(rel_path, manifest, registry_version, indexed_adrs, errors, warnings)
    for rel_path in manifest.drift_watch:
        path = REPO_ROOT / rel_path
        if not path.exists():
            warnings.append(f"drift_watch file missing: {rel_path}")
            continue
        content = path.read_text(encoding="utf-8")
        check_stale_patterns(path, content, manifest.stale_patterns, warnings, label="drift")
        check_stale_patterns(path, content, manifest.obsolete_sprint_patterns, warnings, label="drift sprint")
        check_links(path, content, errors)
    if warnings:
        print("WARNINGS:")
        for warning in warnings:
            print(f"  ! {warning}")
    if errors:
        print("ERRORS:", file=sys.stderr)
        for error in errors:
            print(f"  x {error}", file=sys.stderr)
        if args.warn_only:
            print("(warn-only mode: exiting 0)", file=sys.stderr)
            return 0
        return 1
    print(f"Documentation Gate passed ({len(manifest.tier1)} tier-1 documents).")
    if warnings:
        print(f"{len(warnings)} warning(s) - review before sprint close.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
