#!/usr/bin/env python3
"""
Static security audit for the Jurix repository.

The scanner is intentionally conservative: findings are categorized as BLOCK,
REVIEW or INFO rather than pretending regex can prove a vulnerability. It is
designed to catch accidental regressions in pull requests.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    severity: str
    path: str
    line: int
    rule: str
    message: str


RULES = (
    (
        "BLOCK",
        "hardcoded-secret",
        re.compile(r"""(?:SECRET_KEY|PASSWORD|TOKEN|API_KEY)\s*=\s*["'][^"']{12,}["']"""),
    ),
    ("BLOCK", "shell-true", re.compile(r"""\bshell\s*=\s*True\b""")),
    ("REVIEW", "unsafe-eval", re.compile(r"""(?<!\$)\beval\s*\(|(?<![.\w])exec\s*\(""")),
    ("REVIEW", "raw-innerhtml", re.compile(r"""\.innerHTML\s*=""")),
    ("REVIEW", "dangerous-subprocess", re.compile(r"""\bsubprocess\.(?:run|Popen|call)\s*\(""")),
    (
        "INFO",
        "todo-production",
        re.compile(r"""\bTODO\b.*(?:production|security|release)""", re.IGNORECASE),
    ),
)

# Test code and archived audit probes never ship; only BLOCK rules apply to them.
NON_SHIPPED_PREFIXES = ("tests/", "src/tests/", "docs/audit/")
BASELINE_PATH = Path("scripts/security-audit-baseline.json")
ALLOW_MARKER = "audit: allow"

IGNORE_PARTS = {
    "vendor",
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "staticfiles",
    ".pytest_cache",
    ".history",
    "htmlcov",
    "coverage",
}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in IGNORE_PARTS for part in path.parts):
            continue
        if path.suffix.lower() not in {
            ".py",
            ".js",
            ".mjs",
            ".ts",
            ".html",
            ".yml",
            ".yaml",
            ".env",
            ".toml",
        }:
            continue
        yield path


def scan(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        relative = path.relative_to(root).as_posix()
        is_test_file = "tests" in path.parts or path.name.startswith("test_")
        shipped = not relative.startswith(NON_SHIPPED_PREFIXES)
        for line_number, line in enumerate(text.splitlines(), start=1):
            for severity, rule, pattern in RULES:
                if pattern.search(line):
                    if severity != "BLOCK" and not shipped:
                        continue
                    if f"{ALLOW_MARKER} {rule}" in line:
                        continue
                    if rule == "hardcoded-secret" and (
                        is_test_file or "_DEV_" in line or "_DEV" in line
                    ):
                        continue
                    findings.append(
                        Finding(
                            severity=severity,
                            path=relative,
                            line=line_number,
                            rule=rule,
                            message=line.strip()[:300],
                        )
                    )
    return findings


def count_review(findings: list[Finding]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in findings:
        if item.severity == "REVIEW":
            key = f"{item.path}:{item.rule}"
            counts[key] = counts.get(key, 0) + 1
    return dict(sorted(counts.items()))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--json", type=Path)
    parser.add_argument(
        "--fail-on-review",
        action="store_true",
        help="fail when a file has more REVIEW findings than the committed baseline",
    )
    parser.add_argument("--update-baseline", action="store_true")
    args = parser.parse_args()

    findings = scan(args.root.resolve())
    root = args.root.resolve()
    review = count_review(findings)
    if args.update_baseline:
        text = json.dumps(review, ensure_ascii=False, indent=2) + "\n"
        (root / BASELINE_PATH).write_text(text, encoding="utf-8", newline="\n")
    baseline_file = root / BASELINE_PATH
    baseline = json.loads(baseline_file.read_text("utf-8")) if baseline_file.is_file() else {}
    new_review = {key: n for key, n in review.items() if n > baseline.get(key, 0)}

    payload = {
        "new_review": new_review,
        "findings": [item.__dict__ for item in findings],
        "counts": {
            "BLOCK": sum(item.severity == "BLOCK" for item in findings),
            "REVIEW": sum(item.severity == "REVIEW" for item in findings),
            "INFO": sum(item.severity == "INFO" for item in findings),
        },
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if args.json:
        args.json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    if payload["counts"]["BLOCK"]:
        return 2
    if args.fail_on_review and new_review:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
