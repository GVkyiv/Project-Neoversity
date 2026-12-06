"""Deterministic repository hygiene and integrity verifier for Project Neoversity."""

from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from pathlib import Path

MAX_LINES = 200
MAX_CHARS = 12_000
MAX_BYTES = 24_000

HOT_DASH_CHECK_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "NOW.md",
    "STATE.md",
    "DECISIONS_LOG.md",
    "agent-checks.md",
    "ai-trends/README.md",
    "ai-trends/reviews/README.md",
    "prompts/README.md",
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CODE_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


def check_startup_limits(root: Path) -> list[str]:
    """Verify AGENTS.md size limits and CLAUDE.md @AGENTS.md import."""
    errors: list[str] = []
    agents = root / "AGENTS.md"
    if not agents.exists():
        return ["AGENTS.md is missing"]

    raw = agents.read_bytes()
    text = raw.decode("utf-8")
    lines = len(text.splitlines())
    chars = len(text)
    if lines > MAX_LINES:
        errors.append(f"AGENTS.md lines {lines} > {MAX_LINES}")
    if chars > MAX_CHARS:
        errors.append(f"AGENTS.md chars {chars} > {MAX_CHARS}")
    if len(raw) > MAX_BYTES:
        errors.append(f"AGENTS.md UTF-8 bytes {len(raw)} > {MAX_BYTES}")

    claude = root / "CLAUDE.md"
    if not claude.exists():
        errors.append("CLAUDE.md is missing")
    else:
        first_line = claude.read_text(encoding="utf-8").splitlines()[0].strip() if claude.read_text(encoding="utf-8").splitlines() else ""
        if first_line != "@AGENTS.md":
            errors.append("CLAUDE.md must start with @AGENTS.md")
    return errors


def check_broken_links(root: Path) -> list[str]:
    """Verify relative links in non-lecture markdown files resolve on disk."""
    errors: list[str] = []
    for md in sorted(root.rglob("*.md")):
        if any(part in {".git", "lectures", "archive", ".venv", "node_modules"} for part in md.parts):
            continue
        raw = md.read_text(encoding="utf-8", errors="replace")
        cleaned = CODE_BLOCK_RE.sub("", raw)
        for idx, line in enumerate(cleaned.splitlines(), 1):
            line_no_code = INLINE_CODE_RE.sub("", line)
            for match in LINK_RE.finditer(line_no_code):
                target = match.group(1).split("#")[0].strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "obsidian://")):
                    continue
                decoded = urllib.parse.unquote(target)
                if not (md.parent / decoded).exists():
                    errors.append(f"Broken link in {md.relative_to(root)}:{idx} -> {target}")
    return errors


def check_dashes(root: Path) -> list[str]:
    """Ensure hot instructions, prompts, and READMEs contain no em/en-dashes."""
    errors: list[str] = []
    targets = [root / rel for rel in HOT_DASH_CHECK_FILES]
    targets.extend(sorted((root / "prompts").glob("*.md")))
    targets.extend(sorted((root / ".claude" / "agents").glob("*.md")))

    seen: set[Path] = set()
    for path in targets:
        if path in seen or not path.exists():
            continue
        seen.add(path)
        text = path.read_text(encoding="utf-8")
        for idx, line in enumerate(text.splitlines(), 1):
            if "\u2014" in line or "\u2013" in line:
                errors.append(f"Forbidden em/en-dash in {path.relative_to(root)}:{idx}")
    return errors


def check_skills_parity(root: Path) -> list[str]:
    """Verify .claude/skills and .agents/skills mirrors match byte-for-byte."""
    errors: list[str] = []
    claude_skills = root / ".claude" / "skills"
    agents_skills = root / ".agents" / "skills"
    if not claude_skills.exists() or not agents_skills.exists():
        return ["Missing .claude/skills or .agents/skills directory"]

    for skill_dir in sorted(p for p in claude_skills.iterdir() if p.is_dir()):
        src = skill_dir / "SKILL.md"
        dst = agents_skills / skill_dir.name / "SKILL.md"
        if not src.exists() or not dst.exists():
            errors.append(f"Missing SKILL.md for {skill_dir.name}")
        elif src.read_bytes() != dst.read_bytes():
            errors.append(f"Skill mirror mismatch for {skill_dir.name}")
    return errors


def check_to_learn_frontmatter(root: Path) -> list[str]:
    """Verify required frontmatter keys in to-learn module files."""
    errors: list[str] = []
    to_learn = root / "to-learn"
    if not to_learn.exists():
        return errors
    valid_statuses = {"planned", "in-progress", "done", "paused"}
    for mod in sorted(to_learn.glob("*-module-*.md")):
        lines = mod.read_text(encoding="utf-8").splitlines()[:15]
        kv: dict[str, str] = {}
        for line in lines:
            if ":" in line and not line.startswith("#"):
                k, v = line.split(":", 1)
                kv[k.strip()] = v.strip()
        for req in ("status", "week", "queue"):
            if req not in kv:
                errors.append(f"Missing frontmatter key {req!r} in {mod.relative_to(root)}")
        if "status" in kv and kv["status"] not in valid_statuses:
            errors.append(f"Invalid status {kv['status']!r} in {mod.relative_to(root)}")
    return errors


def check_erc_leaks(root: Path) -> list[str]:
    """Scan public folders if gitignored erc-work/.erc-blocklist.txt exists."""
    blocklist = root / "erc-work" / ".erc-blocklist.txt"
    if not blocklist.exists():
        return []
    terms = [t.strip().lower() for t in blocklist.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
    if not terms:
        return []
    errors: list[str] = []
    for folder in ("tier1", "tier2", "tier3", "capstone-studymate"):
        base = root / folder
        if not base.exists():
            continue
        for md in base.rglob("*.md"):
            txt = md.read_text(encoding="utf-8", errors="replace").lower()
            for term in terms:
                if term in txt:
                    errors.append(f"Potential ERC term {term!r} in {md.relative_to(root)}")
    return errors


def run_all(root: Path) -> list[str]:
    """Run all deterministic repository checks and return error strings."""
    errors: list[str] = []
    errors.extend(check_startup_limits(root))
    errors.extend(check_broken_links(root))
    errors.extend(check_dashes(root))
    errors.extend(check_skills_parity(root))
    errors.extend(check_to_learn_frontmatter(root))
    errors.extend(check_erc_leaks(root))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Project Neoversity repository integrity.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()

    errors = run_all(args.root)
    agents_text = (args.root / "AGENTS.md").read_text(encoding="utf-8")
    agents_bytes = (args.root / "AGENTS.md").read_bytes()
    print(f"AGENTS.md: lines={len(agents_text.splitlines())}, chars={len(agents_text)}, bytes={len(agents_bytes)}")
    if errors:
        print(f"FAIL ({len(errors)} issues):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("OK: all checks passed (0 issues).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
