#!/usr/bin/env python3
"""Argus governance guard.

Enforces the hard rules from .claude/skills/argus-maintenance:
  1. Markdown only — no application code in the knowledge base.
  2. Plans and source playbooks carry the required YAML front matter.

Two entry points share one checker:
  - default (no args): Claude Code PreToolUse hook. Reads the tool-call JSON on
    stdin; exit 2 + stderr blocks the Write/Edit.
  - --staged: git pre-commit. Validates staged files on disk; exit 1 blocks the
    commit.
"""
import json
import os
import re
import subprocess
import sys

# Paths exempt from the markdown-only rule (governance tooling, not KB content).
EXEMPT_PREFIXES = (".claude/", ".githooks/")
EXEMPT_BASENAMES = {".gitignore", ".gitkeep"}

REQUIRED_KEYS = {
    "plan": ["university", "country", "official_domain", "status"],
    "source": ["university", "country", "source_scope", "access_method",
               "playbook_version", "status"],
}
ACCESS_METHODS = {"api", "static-http", "headless-browser", "headed-browser", "pdf"}
STATUSES = {"draft", "active", "needs-repair"}


def repo_root():
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return os.path.abspath(env)
    try:
        out = subprocess.check_output(["git", "rev-parse", "--show-toplevel"])
        return out.decode().strip()
    except Exception:
        return os.getcwd()


def rel(path, root):
    try:
        return os.path.relpath(os.path.abspath(path), root)
    except Exception:
        return path


def is_exempt(relpath):
    base = os.path.basename(relpath)
    return relpath.startswith(EXEMPT_PREFIXES) or base in EXEMPT_BASENAMES


def playbook_kind(relpath):
    """Return 'plan' / 'source' / None for files that need front matter."""
    parts = relpath.split("/")
    if parts[0] == "template":
        if relpath.endswith("university-plan-template.md"):
            return "plan"
        if relpath.endswith("source-playbook-template.md"):
            return "source"
        return None
    # secondary-brain/<cc>/<slug>/<file>.md  (depth 4)
    if parts[0] == "secondary-brain" and len(parts) == 4 and parts[3].endswith(".md"):
        return "plan" if parts[3] == "plan.md" else "source"
    return None


def parse_front_matter(content):
    if not content.startswith("---"):
        return None
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if not m:
        return None
    block = m.group(1)
    keys = {}
    for line in block.splitlines():
        mm = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if mm:
            keys[mm.group(1)] = mm.group(2).strip().strip('"')
    return keys


def check(relpath, content):
    """Return list of error strings for one (path, content) pair."""
    errors = []
    if is_exempt(relpath):
        return errors

    # Rule 1: markdown only.
    if not relpath.endswith(".md"):
        errors.append(
            f"{relpath}: Argus is markdown-only — no application code or non-.md "
            f"content files. (allowed: *.md, .gitkeep, .gitignore, .claude/, .githooks/)"
        )
        return errors  # no point checking front matter on a non-md file

    # Rule 2: front matter on plans / source playbooks (only when we have content).
    kind = playbook_kind(relpath)
    if kind and content is not None:
        keys = parse_front_matter(content)
        if keys is None:
            errors.append(f"{relpath}: missing YAML front matter (must start with '---').")
        else:
            for k in REQUIRED_KEYS[kind]:
                if not keys.get(k):
                    errors.append(f"{relpath}: front matter missing required key '{k}'.")
            if kind == "source" and keys.get("access_method") and \
                    keys["access_method"] not in ACCESS_METHODS:
                errors.append(
                    f"{relpath}: access_method '{keys['access_method']}' not in "
                    f"{sorted(ACCESS_METHODS)}."
                )
            if keys.get("status") and keys["status"] not in STATUSES:
                errors.append(
                    f"{relpath}: status '{keys['status']}' not in {sorted(STATUSES)}."
                )
    return errors


def registry_warnings(root):
    """Repo-wide consistency warnings (never block). Returns list of strings."""
    warnings = []
    sb = os.path.join(root, "secondary-brain")
    if not os.path.isdir(sb):
        return warnings

    # Declared counts in root index.md: rows like "| Singapore (sg) | ... | 1 |".
    declared = {}
    idx = os.path.join(root, "index.md")
    if os.path.isfile(idx):
        with open(idx, encoding="utf-8") as f:
            for line in f:
                m = re.search(r"\(([a-z]{2})\)\s*\|.*\|\s*(\d+)\s*\|\s*$", line)
                if m:
                    declared[m.group(1)] = int(m.group(2))

    for cc in sorted(os.listdir(sb)):
        ccdir = os.path.join(sb, cc)
        if not os.path.isdir(ccdir):
            continue
        # University folders = subdirs containing plan.md.
        unis = [d for d in os.listdir(ccdir)
                if os.path.isdir(os.path.join(ccdir, d))
                and os.path.isfile(os.path.join(ccdir, d, "plan.md"))]
        # Folders missing a plan.md.
        for d in os.listdir(ccdir):
            p = os.path.join(ccdir, d)
            if os.path.isdir(p) and not os.path.isfile(os.path.join(p, "plan.md")):
                warnings.append(f"secondary-brain/{cc}/{d}/ has no plan.md.")

        actual = len(unis)
        if cc in declared and declared[cc] != actual:
            warnings.append(
                f"index.md says {cc} has {declared[cc]} universities, but "
                f"secondary-brain/{cc}/ has {actual} (folders with plan.md).")
        elif cc not in declared and actual:
            warnings.append(f"index.md has no count row for {cc} (found {actual}).")

        # Each university folder should be linked in the country registry.
        creg = os.path.join(ccdir, "index.md")
        reg_txt = ""
        if os.path.isfile(creg):
            with open(creg, encoding="utf-8") as f:
                reg_txt = f.read()
        for u in unis:
            if u not in reg_txt:
                warnings.append(
                    f"secondary-brain/{cc}/{u}/ is not listed in "
                    f"secondary-brain/{cc}/index.md.")
    return warnings


def run_precommit():
    root = repo_root()
    try:
        out = subprocess.check_output(
            ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"], cwd=root)
    except Exception as e:
        print(f"argus-guard: could not list staged files: {e}", file=sys.stderr)
        return 0
    errors = []
    for relpath in out.decode().splitlines():
        relpath = relpath.strip()
        if not relpath:
            continue
        kind = playbook_kind(relpath)
        content = None
        if relpath.endswith(".md") and kind:
            try:
                with open(os.path.join(root, relpath), encoding="utf-8") as f:
                    content = f.read()
            except FileNotFoundError:
                content = None
        errors += check(relpath, content)
    for w in registry_warnings(root):
        print(f"⚠ argus-guard: {w}", file=sys.stderr)
    if errors:
        print("✗ Argus governance checks failed (commit blocked):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        print("\nSee .claude/skills/argus-maintenance/SKILL.md", file=sys.stderr)
        return 1
    return 0


def run_hook():
    root = repo_root()
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # not a hook payload; don't block
    tool = data.get("tool_name", "")
    ti = data.get("tool_input", {}) or {}
    if tool not in ("Write", "Edit", "MultiEdit"):
        sys.exit(0)
    path = ti.get("file_path") or ti.get("path")
    if not path:
        sys.exit(0)
    relpath = rel(path, root)
    content = ti.get("content") if tool == "Write" else None  # Edit gives a fragment
    errors = check(relpath, content)
    if errors:
        print("Argus governance guard blocked this change:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        print("See .claude/skills/argus-maintenance/SKILL.md", file=sys.stderr)
        sys.exit(2)  # exit 2 → Claude Code blocks the tool call
    sys.exit(0)


if __name__ == "__main__":
    if "--staged" in sys.argv:
        sys.exit(run_precommit())
    run_hook()
