#!/usr/bin/env python3
"""Pre-flight public repository security and privacy scanner.

Scans the entire repository tree (excluding .git and scratch/) to ensure zero
leakage of local Windows paths, user profile leaves, OneDrive org strings,
credentials, .env files, or Better BibTeX attachment lines ('file = {').

Exits 0 on clean pass; exits non-zero if any violation is detected.
"""

from __future__ import annotations

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import os
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

# Forbidden patterns
FORBIDDEN_REGEXES = [
    (re.compile(r"C:\\Users\\[a-zA-Z0-9_\-\.]+", re.IGNORECASE), "Windows user profile path"),
    (re.compile(r"OneDrive\s*-\s*Delft", re.IGNORECASE), "OneDrive organization name"),
    (re.compile(r"file\s*=\s*\{", re.IGNORECASE), "BibTeX local file attachment field"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS Access Key ID"),
    (re.compile(r"ghp_[a-zA-Z0-9]{36}"), "GitHub Personal Access Token"),
    (re.compile(r"-----BEGIN (RSA|OPENSSH|EC) PRIVATE KEY-----"), "Private cryptographic key"),
]

# Forbidden filenames
FORBIDDEN_FILENAMES = {".env", "BEP_SOURCE_MAP.md", "local_paths.json"}

# Ignored directory patterns
IGNORED_DIRS = {".git", ".venv", "scratch", "__pycache__", ".pytest_cache", ".ruff_cache"}


def scan_repository() -> int:
    violations = []
    checked_files = 0

    for root, dirs, files in os.walk(REPO_ROOT):
        # Prune ignored directories in-place
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]

        for file_name in files:
            # Check forbidden filenames
            if file_name in FORBIDDEN_FILENAMES or file_name.endswith(".env"):
                violations.append((os.path.join(root, file_name), 0, f"Forbidden file name: {file_name}"))
                continue

            file_path = Path(root) / file_name
            rel_path = file_path.relative_to(REPO_ROOT)

            # Skip binaries and images for regex scanning
            if file_path.suffix.lower() in {".png", ".jpg", ".jpeg", ".ico", ".svg", ".zip", ".pdf", ".pyc"}:
                continue

            checked_files += 1
            try:
                path_str = str(file_path.resolve())
                if sys.platform == "win32" and not path_str.startswith("\\\\?\\"):
                    path_str = "\\\\?\\" + path_str
                with open(path_str, "r", encoding="utf-8", errors="replace") as f:
                    content = f.read()
            except Exception as e:
                violations.append((str(rel_path), 0, f"Unreadable file: {e}"))
                continue

            for line_no, line in enumerate(content.splitlines(), start=1):
                # Exempt self-references inside this scanner script or AGENTS.md rule citations
                if "scripts/preflight_public_scan.py" in str(rel_path).replace("\\", "/"):
                    continue
                if rel_path.name == "AGENTS.md" or "SUPERVISOR_BRANCH_GUIDE" in rel_path.name:
                    # In rules and guides, check whether line is a rule definition or literal leak
                    if "stop-list" in line.lower() or "forbidden" in line.lower() or "never" in line.lower() or "r-public" in line.lower() or "machine-specific" in line.lower():
                        continue

                for regex, desc in FORBIDDEN_REGEXES:
                    if regex.search(line):
                        violations.append((str(rel_path), line_no, f"{desc}: {line.strip()[:100]}"))

    print(f"[preflight_public_scan] Scanned {checked_files} text files across repository.")
    if violations:
        print(f"\nFAIL: {len(violations)} privacy/security violation(s) found:")
        for path, line_no, detail in violations:
            print(f"  {path}:{line_no} -> {detail}")
        return 1

    print("\nPASS -- Zero forbidden paths, credentials, or privacy leaks detected.")
    return 0


if __name__ == "__main__":
    sys.exit(scan_repository())
