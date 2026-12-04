#!/usr/bin/env python3
"""Offline-safety checks shared by `make verify-safety` and CI.

Five rules, each of which has caught (or would have caught) a real problem:

1. Test code must not import a network library.
2. Runtime code (`demo-*/student`, `shared/`) must not import one either.
   `shared/reproducibility.py` is exempt: it imports ``socket`` only to replace
   it with a guard that raises.
3. No credential-shaped strings.  The check matches a token shape, not a bare
   prefix, because ordinary words such as "risk-assessment" contain "sk-" and
   made the old prefix check fail on every run without finding anything.
4. Test code must not reference an external URL.  ``example.com`` and RFC 1918
   addresses are allowed: the fixtures are synthetic.
5. No tracked text file may name a home directory or the private research tree.
   The repository is public and is cloned on its own, so a path such as
   ``/Users/<name>/Projects`` would point at a folder a reader does not have.
   Synthetic homes (``asmith``, ``appuser``, ``user``, ``alice``, ``bob``,
   ``example``) are allowed: the fixtures use them on purpose.

Run from the repository root:

    python3 tools/check_safety.py
"""
from __future__ import annotations

import ipaddress
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent

NETWORK_IMPORT = re.compile(
    r"^(?:"
    r"import\s+(?:socket|requests|aiohttp|httpx)\b"
    r"|import\s+http\.client\b"
    r"|from\s+(?:socket|requests|aiohttp|httpx|http\.client)\b"
    r"|(?:import|from)\s+urllib\.(?:request|error)\b"
    r"|from\s+urllib\s+import\s+(?:request|error)\b"
    r")"
)
CREDENTIAL = re.compile(
    r"sk-[A-Za-z0-9]{20,}"
    r"|gh[pousr]_[A-Za-z0-9]{30,}"
    r"|github_pat_[A-Za-z0-9_]{50,}"
    r"|AKIA[0-9A-Z]{16}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
)
URL = re.compile(r"https?://[^\s\"'<>)]+")
ALLOWED_HOSTS = {"localhost", "example.com", "example.org", "example.net"}
SKIP_PARTS = {".git", ".venv", "__pycache__", "results", "node_modules", "site"}

# Rule 5: a home directory or the private research tree.  Group 1 is the account
# name, which is matched against the synthetic allowlist.
HOME_PATH = re.compile(r"(?<![\w.:/-])/(?:Users|home)/([A-Za-z][\w.-]*)")
PRIVATE_TREE = re.compile(r"_external_data_shared|agentic-security-papers|SHARED_DATA_ACCESS")
SYNTHETIC_HOMES = {"asmith", "jdoe", "appuser", "user", "alice", "bob", "example",
                   "student", "analyst"}
TEXT_GLOBS = ("**/*.md", "**/*.py", "**/*.json", "**/*.yml", "**/*.yaml", "**/*.toml",
              "**/*.sh", "**/*.txt", "**/*.cff", "**/Makefile", "**/Dockerfile")


def files(*patterns: str) -> list[Path]:
    found: set[Path] = set()
    for pattern in patterns:
        found.update(ROOT.glob(pattern))
    return sorted(p for p in found if p.is_file() and not SKIP_PARTS.intersection(p.parts))


def test_files() -> list[Path]:
    return [p for p in files("**/*test*.py") if "demo-" in str(p) or p.parent == ROOT / "tests"]


def runtime_files() -> list[Path]:
    return [
        p
        for p in files("demo-*/student/**/*.py", "shared/**/*.py")
        if p.name != "reproducibility.py"
    ]


def is_local_host(host: str) -> bool:
    if not host:
        return True
    if any(host == name or host.endswith("." + name) for name in ALLOWED_HOSTS):
        return True
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        return False
    return address.is_private or address.is_loopback or address.is_link_local


def main() -> int:
    failures: list[str] = []

    by_line = {p: p.read_text(errors="replace").splitlines() for p in files("**/*.py")}

    for path in test_files():
        for number, line in enumerate(by_line.get(path, []), 1):
            if NETWORK_IMPORT.match(line):
                failures.append(f"{path.relative_to(ROOT)}:{number}: network import in test code")

    for path in runtime_files():
        for number, line in enumerate(by_line.get(path, []), 1):
            if NETWORK_IMPORT.match(line):
                failures.append(f"{path.relative_to(ROOT)}:{number}: network import in runtime code")

    for path in files("**/*.py", "**/*.json", "**/*.yml", "**/*.yaml"):
        if ".github" in path.parts:
            continue
        for number, line in enumerate(by_line.get(path) or path.read_text(errors="replace").splitlines(), 1):
            match = CREDENTIAL.search(line)
            if match:
                failures.append(
                    f"{path.relative_to(ROOT)}:{number}: credential-shaped string "
                    f"({match.group(0)[:12]}...)"
                )

    for path in test_files():
        for number, line in enumerate(by_line.get(path, []), 1):
            for url in URL.findall(line):
                if not is_local_host(urlparse(url).hostname or ""):
                    failures.append(f"{path.relative_to(ROOT)}:{number}: external URL {url}")

    for path in files(*TEXT_GLOBS):
        if ".github" in path.parts or path == Path(__file__).resolve():
            continue
        for number, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
            if PRIVATE_TREE.search(line):
                failures.append(
                    f"{path.relative_to(ROOT)}:{number}: names the private research tree"
                )
            for account in HOME_PATH.findall(line):
                if account.lower() not in SYNTHETIC_HOMES:
                    failures.append(
                        f"{path.relative_to(ROOT)}:{number}: home path for account "
                        f"'{account}' (use a synthetic home such as 'user')"
                    )

    if failures:
        print("Safety check FAILED")
        for failure in failures:
            print(f"  - {failure}")
        return 1

    print(
        "Safety check passed: no network imports, no credential-shaped strings, "
        "no external URLs in tests, no private paths"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
