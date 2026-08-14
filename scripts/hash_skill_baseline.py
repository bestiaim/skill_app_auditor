import hashlib
import json
import os

SKILL_DIRS = ["SKILL.md", "rules", "checks", "knowledge", "workflows", "playbooks",
              "frameworks", "adapters", "templates", "tools"]

EXCLUDE_DIRS = {".pdf", ".png", ".jpg", ".jpeg", ".gif"}
EXCLUDE_PREFIXES = (".",)

OUT_PRE = "phase4b/results/baseline"
OUT = os.path.join(OUT_PRE, "skill-baseline.sha256")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def walk_entries():
    entries = []
    for item in SKILL_DIRS:
        if item == "SKILL.md":
            if os.path.exists(item):
                entries.append((item, item))
            continue
        if not os.path.isdir(item):
            continue
        for root, dirs, files in os.walk(item):
            dirs[:] = [d for d in dirs if not d.startswith(EXCLUDE_PREFIXES)
                       and not d.endswith((".venv", ".git", "__pycache__", "node_modules"))]
            for fn in sorted(files):
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, ".").replace(os.sep, "/")
                entries.append((rel, full))
    entries.sort(key=lambda x: x[0])
    return entries


def main():
    entries = walk_entries()
    lines = [f"{sha256_file(full)}  {rel}" for rel, full in entries]
    os.makedirs(OUT_PRE, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    manifest_sha = sha256_file(OUT)
    print("skill functional files:", len(lines))
    print("skill-baseline.sha256  ->", OUT)
    print("manifest composite     ->", manifest_sha)
    return entries


if __name__ == "__main__":
    main()