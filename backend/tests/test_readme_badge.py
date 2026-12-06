"""Tests for the README skill-count badge parser used by the CI regression guard.

The guard treats the shields.io badge in README.md as the single source of
truth for the expected skill count, so these tests pin its parsing behavior.
"""

from pathlib import Path
import sys

import pytest

# scripts/ is not a package; import the guard module by path.
SCRIPTS_DIR = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import validate_skills  # noqa: E402


class TestReadExpectedSkillCount:
    def test_reads_count_from_badge(self, tmp_path):
        readme = tmp_path / "README.md"
        readme.write_text(
            "# Title\n\n![skills](https://img.shields.io/badge/skills-78-blue)\n",
            encoding="utf-8",
        )
        assert validate_skills.read_expected_skill_count(readme) == 78

    def test_missing_badge_returns_none(self, tmp_path):
        readme = tmp_path / "README.md"
        readme.write_text("# Title\n\nNo badge here.\n", encoding="utf-8")
        assert validate_skills.read_expected_skill_count(readme) is None

    def test_missing_file_returns_none(self, tmp_path):
        assert validate_skills.read_expected_skill_count(tmp_path / "nope.md") is None

    def test_ignores_unrelated_shields_badge(self, tmp_path):
        readme = tmp_path / "README.md"
        readme.write_text(
            "![build](https://img.shields.io/badge/build-passing-green)\n",
            encoding="utf-8",
        )
        assert validate_skills.read_expected_skill_count(readme) is None
