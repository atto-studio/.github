#!/usr/bin/env python3
"""Dependency-free structural validation for the Atto Studio governance repo.

This script intentionally uses only the Python standard library. It does not
attempt to be a full YAML parser; it performs the structural checks that matter
for governance: required files exist, workflows are safe (read-only, pinned
actions, no pull_request_target), and issue forms are well-formed enough for
GitHub to accept them.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "profile/README.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/dependabot.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/workflows/rust-ci.yml",
    ".github/workflows/ci.yml",
    "scripts/validate_governance.py",
]

FAILURES = []
CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        FAILURES.append(message)


def read(relative):
    path = ROOT / relative
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")


def top_level_keys(text):
    keys = []
    for line in text.splitlines():
        match = re.match(r"^([A-Za-z0-9_.-]+):", line)
        if match:
            keys.append(match.group(1))
    return keys


def indented_block(text, key):
    """Return the raw indented lines following a top-level ``key:`` line."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not re.match(r"^" + re.escape(key) + r":\s*(#.*)?$", line):
            continue
        block = []
        for follow in lines[index + 1 :]:
            if follow.strip() == "" or follow.lstrip().startswith("#"):
                continue
            if not follow.startswith((" ", "\t")):
                break
            block.append(follow)
        return block
    return None


def validate_workflow(relative, text):
    check(
        "pull_request_target" not in text,
        f"{relative}: must not use the pull_request_target trigger",
    )
    check("secrets." not in text, f"{relative}: workflows must not reference secrets")
    keys = top_level_keys(text)
    check("on" in keys, f"{relative}: missing top-level 'on' trigger")
    check("jobs" in keys, f"{relative}: missing top-level 'jobs'")

    # Top-level permissions must exist and be read-only.
    permission_lines = [
        line for line in text.splitlines() if re.match(r"^permissions:", line)
    ]
    check(
        len(permission_lines) == 1,
        f"{relative}: expected exactly one top-level permissions block",
    )
    if len(permission_lines) == 1:
        inline = permission_lines[0].split(":", 1)[1].strip()
        if inline and not inline.startswith("#"):
            check(
                inline in ("{}", "read-all"),
                f"{relative}: top-level permissions must be empty or read-only",
            )
        block = indented_block(text, "permissions") or []
        for line in block:
            match = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(\S+)", line)
            check(match is not None, f"{relative}: unparsable permissions line: {line!r}")
            if match:
                scope, value = match.group(1), match.group(2)
                check(
                    "write" not in value,
                    f"{relative}: permissions must not grant write to {scope}",
                )
                check(
                    value in ("read", "none"),
                    f"{relative}: permissions.{scope} must be read or none",
                )

    # Every action reference must be pinned to a full 40-hex commit SHA.
    uses_lines = [
        line
        for line in text.splitlines()
        if re.match(r"^\s*(?:-\s*)?uses:\s*\S+", line)
    ]
    check(len(uses_lines) > 0, f"{relative}: expected at least one pinned action")
    for line in uses_lines:
        reference = line.split("uses:", 1)[1].strip()
        reference = reference.split("#", 1)[0].strip()
        if reference.startswith("./"):
            continue
        match = re.match(r"^[^@\s]+@([0-9a-f]{40})$", reference)
        check(
            match is not None,
            f"{relative}: action '{reference}' must be pinned to a 40-hex commit SHA",
        )
        check(
            "#" in line,
            f"{relative}: pinned action '{reference}' needs a version comment",
        )


def validate_issue_form(relative, text):
    keys = top_level_keys(text)
    for required in ("name", "description", "body"):
        check(required in keys, f"{relative}: missing top-level '{required}'")
    check(
        "pull_request_target" not in text,
        f"{relative}: unexpected pull_request_target",
    )

    lines = text.splitlines()
    entries = []
    current = None
    for line in lines:
        match = re.match(r"^\s+-\s+type:\s*([A-Za-z0-9_-]+)\s*$", line)
        if match:
            current = {"type": match.group(1), "lines": []}
            entries.append(current)
            continue
        if current is not None:
            current["lines"].append(line)

    check(len(entries) > 0, f"{relative}: body has no form elements")
    for entry in entries:
        body = "\n".join(entry["lines"])
        check(
            re.search(r"^\s+attributes:\s*$", body, re.MULTILINE) is not None,
            f"{relative}: form element '{entry['type']}' is missing attributes",
        )
        if entry["type"] in ("input", "textarea", "dropdown", "checkboxes"):
            check(
                re.search(r"^\s+id:\s*\S+", body, re.MULTILINE) is not None,
                f"{relative}: form element '{entry['type']}' is missing an id",
            )
    if "bug" in relative:
        check(
            re.search(r"SECURITY\.md", text) is not None,
            f"{relative}: bug form should link to SECURITY.md",
        )


def validate_config(relative, text):
    check("blank_issues_enabled:" in text, f"{relative}: missing blank_issues_enabled")
    check("contact_links:" in text, f"{relative}: missing contact_links")
    check("SECURITY.md" in text, f"{relative}: contact_links should reference SECURITY.md")


def main():
    for relative in REQUIRED_FILES:
        check((ROOT / relative).is_file(), f"missing required file: {relative}")

    license_path = ROOT / "LICENSE"
    check(license_path.is_file(), "LICENSE must be present (licensing decided: MIT)")
    if license_path.is_file():
        check(
            license_path.read_text(encoding="utf-8").startswith("MIT License"),
            "LICENSE must be the MIT license text",
        )

    for relative in (
        ".github/workflows/rust-ci.yml",
        ".github/workflows/ci.yml",
    ):
        text = read(relative)
        if text is not None:
            validate_workflow(relative, text)

    for relative in (
        ".github/ISSUE_TEMPLATE/bug_report.yml",
        ".github/ISSUE_TEMPLATE/feature_request.yml",
    ):
        text = read(relative)
        if text is not None:
            validate_issue_form(relative, text)

    config = read(".github/ISSUE_TEMPLATE/config.yml")
    if config is not None:
        validate_config(".github/ISSUE_TEMPLATE/config.yml", config)

    dependabot = read(".github/dependabot.yml")
    if dependabot is not None:
        check(
            re.search(r"^version:\s*2\s*$", dependabot, re.MULTILINE) is not None,
            ".github/dependabot.yml: expected version: 2",
        )
        check(
            "package-ecosystem: github-actions" in dependabot,
            ".github/dependabot.yml: expected the github-actions ecosystem",
        )

    profile = read("profile/README.md")
    if profile is not None:
        for tool in (
            "attoc",
            "atto-index.rs",
            "atto-profiler.rs",
            "atto-debugger.rs",
            "atto-coverage.rs",
        ):
            check(tool in profile, f"profile/README.md: should mention {tool}")
        check(
            "no releases yet" in profile,
            "profile/README.md: must state the honest release status",
        )

    # YAML indentation must never use tabs.
    for relative in REQUIRED_FILES:
        text = read(relative)
        if text is None or not relative.endswith((".yml", ".yaml")):
            continue
        check(
            not any(
                line.startswith("\t") or re.match(r"^ +\t", line)
                for line in text.splitlines()
            ),
            f"{relative}: YAML indentation must use spaces, not tabs",
        )

    print(f"checked {CHECKS} governance assertions across {len(REQUIRED_FILES)} files")
    if FAILURES:
        print(f"FAILED: {len(FAILURES)} problem(s)")
        for failure in FAILURES:
            print(f"  - {failure}")
        return 1
    print("PASS: governance templates and workflows are structurally valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
