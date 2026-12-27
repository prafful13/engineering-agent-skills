"""Unit tests for engineering-agent-skills plugin structure and PII hygiene."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_plugin  # noqa: E402


class TestEngineeringAgentSkillsPlugin(unittest.TestCase):
    def test_repo_passes_validation(self) -> None:
        errors = validate_plugin.validate_repo(ROOT)
        self.assertEqual(errors, [])

    def test_plugin_has_expected_core_skills(self) -> None:
        skills = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        for expected in (
            "distinguished-code-review",
            "karpathy-coding-guidelines",
            "systematic-debugging",
            "test-driven-development",
            "verification-before-completion",
            "staff-product-manager",
            "staff-design-doc",
            "go-infra-engineering",
            "k3s-bazel-devex",
            "otel-observability-stack",
            "github-actions-ci-patterns",
            "oss-repo-launch-playbook",
        ):
            self.assertIn(expected, skills)

    def test_validator_catches_pii_and_bad_frontmatter(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            (tmp / "plugin.json").write_text(
                json.dumps(
                    {
                        "name": "demo",
                        "displayName": "Demo",
                        "description": "Demo",
                        "version": "0.1.0",
                        "author": "Test",
                    }
                ),
                encoding="utf-8",
            )
            bad_skill = tmp / "skills" / "demo-skill"
            bad_skill.mkdir(parents=True)
            (bad_skill / "SKILL.md").write_text(
                "---\nname: wrong-name\ndescription: test\n---\n\nLeaked /Users/alice/secret\n",
                encoding="utf-8",
            )
            errors = validate_plugin.validate_repo(tmp)
            self.assertTrue(any("wrong-name" in e for e in errors))
            self.assertTrue(any("hardcoded macOS user path" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
