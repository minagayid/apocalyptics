#!/usr/bin/env python3
"""Validate the repository's offline operations contracts.

The validator is intentionally dependency-free so it can run on a salvaged
machine and in CI. It checks repository shape, local Markdown links, acquisition
metadata, and JSON drill records without downloading or modifying anything.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    from build_index import _gather_markdown, validate_sources
except ImportError:  # pragma: no cover - supports importing from the repo root
    from tools.build_index import _gather_markdown, validate_sources


REQUIRED_PATHS = (
    "README.md",
    "LICENSE",
    "library/00-index.md",
    "docs/threat-model.md",
    "docs/testing-and-validation.md",
    "docs/capability-dependency-map.md",
    "acquire/sources.tsv",
    "acquire/download.sh",
    "acquire/verify.sh",
    "tools/build_index.py",
)
SOURCE_COLUMNS = ("category", "name", "url", "kind", "format", "license", "sha256")
DRILL_STATUSES = {"planned", "in_progress", "complete", "blocked", "cancelled"}
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def _iso(value: Any, field: str, errors: list[str]) -> None:
    if not isinstance(value, str):
        errors.append(f"{field} must be an ISO-8601 string")
        return
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{field} is not an ISO-8601 timestamp")
        return
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        errors.append(f"{field} must include a timezone")


def validate_structure(root: Path) -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_PATHS:
        if not (root / relative).is_file():
            errors.append(f"missing required file: {relative}")
    errors.extend(validate_sources(_gather_markdown(root), root=root))
    return errors


def validate_sources_tsv(path: Path) -> list[str]:
    errors: list[str] = []
    names: set[str] = set()
    with path.open(encoding="utf-8", newline="") as handle:
        rows = csv.reader((line for line in handle if not line.lstrip().startswith("#")), delimiter="\t")
        for line_number, row in enumerate(rows, start=1):
            if not row or not any(cell.strip() for cell in row):
                continue
            if len(row) != len(SOURCE_COLUMNS):
                errors.append(f"{path.name}:{line_number} must have {len(SOURCE_COLUMNS)} tab-separated columns")
                continue
            category, name, url, kind, file_format, license_name, sha256 = (cell.strip() for cell in row)
            if not category or not name or not url or not kind or not file_format or not license_name:
                errors.append(f"{path.name}:{line_number} has an empty required field")
            if name in names:
                errors.append(f"{path.name}:{line_number} duplicates source name {name}")
            names.add(name)
            if kind == "direct":
                if not re.match(r"^https?://", url):
                    errors.append(f"{path.name}:{line_number} direct source URL must be http(s)")
                if not SHA256_RE.fullmatch(sha256):
                    errors.append(f"{path.name}:{line_number} direct source must pin a 64-character SHA-256")
            elif kind != "catalog":
                errors.append(f"{path.name}:{line_number} kind must be direct or catalog")
    return errors


def validate_drills(root: Path) -> list[str]:
    errors: list[str] = []
    directory = root / "drills"
    if not directory.is_dir():
        return ["missing drills directory"]
    records = sorted(directory.glob("*.json"))
    if not records:
        return ["drills directory must contain at least one JSON record"]
    required = {"drill_id", "status", "scenario", "scope", "owner", "started_at", "next_review_at", "observations", "corrective_actions"}
    for path in records:
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.relative_to(root)} is not valid JSON: {exc}")
            continue
        if not isinstance(value, dict):
            errors.append(f"{path.relative_to(root)} must contain a JSON object")
            continue
        missing = sorted(required - set(value))
        if missing:
            errors.append(f"{path.relative_to(root)} missing fields: {', '.join(missing)}")
            continue
        for field in ("drill_id", "scenario", "scope", "owner"):
            if not isinstance(value[field], str) or not value[field].strip():
                errors.append(f"{path.relative_to(root)} field {field} must be a non-empty string")
        if value["status"] not in DRILL_STATUSES:
            errors.append(f"{path.relative_to(root)} status must be one of {sorted(DRILL_STATUSES)}")
        _iso(value["started_at"], f"{path.name}:started_at", errors)
        _iso(value["next_review_at"], f"{path.name}:next_review_at", errors)
        for field in ("observations", "corrective_actions"):
            if not isinstance(value[field], list) or not all(isinstance(item, str) for item in value[field]):
                errors.append(f"{path.relative_to(root)} field {field} must be a list of strings")
    return errors


def validate(root: Path) -> list[str]:
    errors = validate_structure(root)
    sources = root / "acquire/sources.tsv"
    if sources.is_file():
        errors.extend(validate_sources_tsv(sources))
    errors.extend(validate_drills(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Apocalyptics operational contracts")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--json", action="store_true", dest="as_json", help="emit machine-readable results")
    args = parser.parse_args(argv)
    root = args.repo.resolve()
    errors = validate(root)
    result = {"valid": not errors, "repository": str(root), "errors": errors}
    if args.as_json:
        print(json.dumps(result, indent=2))
    elif errors:
        print("Operations validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
    else:
        print(f"Operations validation passed for {root}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
