#!/usr/bin/env python3
"""Canonical functional baseline hasher (Phase 5B.3.2 hardened).

Computes the canonical functional composite over the public functional
inventory (SKILL.md + the 9 functional directories) using the canonical
integrity methodology (see PHASE-5B3.2-HASH-METHODOLOGY.md):

  * Per-file digest  : SHA-256 over the LF-normalized file bytes
                       (== Git canonical blob bytes; OS-independent).
  * Path ordering    : lexicographic relative paths using "/".
  * Line format      : "<sha256>  <relative-path>" (two spaces).
  * Encoding         : UTF-8, no BOM.
  * Newline framing  : LF; trailing newline after the last line.
  * Composite        : SHA-256 of the resulting frame bytes.

The composite therefore does NOT depend on the working-tree line endings
(core.autocrlf / eol) and reproduces the same value on Windows, Linux,
clean checkouts, and GitHub source archives for identical logical content.

Invariants:
  - Inventory is derived from `git ls-files` (tracked files only), so it
    never includes private, temporary, or development-archive files.
  - Only files under the functional inventory prefixes are hashed.
  - Missing tracked files cause a hard failure.
  - No absolute paths are embedded in the output.

Usage:
  python scripts/hash_skill_baseline.py            # write baseline + print composite
  python scripts/hash_skill_baseline.py --verify   # recompute + compare with existing file
  python scripts/hash_skill_baseline.py --out FILE # override output path
"""

import argparse
import hashlib
import os
import subprocess
import sys

FUNCTIONAL_INVENTORY = [
    "SKILL.md",
    "rules",
    "checks",
    "knowledge",
    "workflows",
    "playbooks",
    "frameworks",
    "adapters",
    "templates",
    "tools",
]

METHODOLOGY = "canonical-v1"

DEFAULT_OUT = os.path.join("phase4b", "results", "baseline", "skill-baseline.sha256")

# Path prefixes that must never be hashed (defense-in-depth; inventory is
# already restricted to FUNCTIONAL_INVENTORY).
FORBIDDEN_PREFIXES = (
    "examples/",
    "scripts/",
    "tools/build_",
    "tools/compare_",
    "tools/generate_",
    ".gitattributes",
    "PUBLIC-FILE-MANIFEST",
    "PUBLICATION-MANIFEST",
    "RELEASE-MANIFEST",
)


def _git_ls_files(prefix):
    proc = subprocess.run(
        ["git", "ls-files", "--", prefix],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        sys.exit(f"FATAL: git ls-files failed for '{prefix}': {proc.stderr}")
    return [line for line in proc.stdout.splitlines() if line.strip()]


def lf_normalize(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_lf_bytes(path: str) -> bytes:
    with open(path, "rb") as f:
        return lf_normalize(f.read())


def functional_inventory(repo_root: str):
    """Return sorted list of tracked functional files (relative paths)."""
    paths = set()
    for prefix in FUNCTIONAL_INVENTORY:
        paths.update(_git_ls_files(prefix))
    banned = [p for p in paths if p.startswith(FORBIDDEN_PREFIXES)]
    if banned:
        sys.exit(f"FATAL: functional inventory contains forbidden paths: {banned}")
    return sorted(paths)


def canonical_composite(repo_root: str, paths):
    lines = []
    missing = []
    for rel in paths:
        full = os.path.join(repo_root, rel)
        if not os.path.isfile(full):
            missing.append(rel)
            continue
        lines.append(f"{sha256_bytes(read_lf_bytes(full))}  {rel}")
    if missing:
        sys.exit("FATAL: missing functional files: " + ", ".join(missing))
    frame = ("\n".join(lines) + "\n").encode("utf-8")
    return frame, lines


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verify", action="store_true",
                    help="recompute and compare against the existing baseline file")
    ap.add_argument("--out", default=None, help="output baseline path (default: phase4b/results/baseline/skill-baseline.sha256)")
    ap.add_argument("--repo", default=".", help="repository root (default: current dir)")
    args = ap.parse_args()

    repo_root = os.path.abspath(args.repo)
    paths = functional_inventory(repo_root)
    frame, lines = canonical_composite(repo_root, paths)
    composite = sha256_bytes(frame)

    if args.verify:
        out = args.out or DEFAULT_OUT
        if not os.path.isfile(out):
            sys.exit(f"FATAL: baseline file not found: {out}")
        with open(out, "rb") as f:
            existing_frame = f.read()
        existing_frame = existing_frame.replace(b"\r\n", b"\n")
        expected = sha256_bytes(existing_frame)
        print(f"skill functional files : {len(lines)}")
        print(f"methodology             : {METHODOLOGY}")
        print(f"composite (recomputed)  : {composite}")
        print(f"composite (on disk)     : {expected}")
        if expected != composite:
            print("RESULT: FAIL - baseline does not match canonical composite")
            return 1
        print("RESULT: PASS - baseline matches canonical composite")
        return 0

    out = args.out or DEFAULT_OUT
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(frame)
    print(f"skill functional files : {len(lines)}")
    print(f"skill-baseline.sha256  -> {out}")
    print(f"manifest composite     -> {composite}")
    print(f"methodology            : {METHODOLOGY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
