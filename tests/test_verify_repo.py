"""Unit tests for scripts/verify_repo.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import verify_repo  # noqa: E402


class VerifyRepoTests(unittest.TestCase):
    def _make_minimal_repo(self, root: Path) -> None:
        (root / "AGENTS.md").write_text("# AGENTS\n\nValid startup file.\n", encoding="utf-8")
        (root / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
        (root / ".claude" / "skills" / "demo").mkdir(parents=True)
        (root / ".agents" / "skills" / "demo").mkdir(parents=True)
        (root / ".claude" / "skills" / "demo" / "SKILL.md").write_text("same", encoding="utf-8")
        (root / ".agents" / "skills" / "demo" / "SKILL.md").write_text("same", encoding="utf-8")
        (root / "prompts").mkdir()
        (root / "prompts" / "README.md").write_text("# Prompts\n", encoding="utf-8")

    def test_minimal_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_minimal_repo(root)
            self.assertEqual(verify_repo.run_all(root), [])

    def test_catches_dash_broken_link_and_skill_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_minimal_repo(root)
            (root / "README.md").write_text("Bad \u2014 dash [missing](nope.md)\n", encoding="utf-8")
            (root / ".agents" / "skills" / "demo" / "SKILL.md").write_text("diff", encoding="utf-8")
            errs = verify_repo.run_all(root)
            self.assertTrue(any("Forbidden em/en-dash" in e for e in errs))
            self.assertTrue(any("Broken link" in e for e in errs))
            self.assertTrue(any("Skill mirror mismatch" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
