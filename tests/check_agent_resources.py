from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_SKILLS = (
    "frontend-design",
    "web-design-guidelines",
    "accessibility",
    "test-driven-development",
    "systematic-debugging",
    "skill-authoring-quality",
    "static-site-architecture",
    "privacy-security-review",
    "wellbeing-content-safety",
    "india-support-source-verification",
    "release-qa",
)

CODEX_AGENTS = (
    "design-reviewer.toml",
    "accessibility-reviewer.toml",
    "privacy-security-reviewer.toml",
    "wellbeing-content-reviewer.toml",
    "source-verifier.toml",
    "test-engineer.toml",
    "docs-maintainer.toml",
)

class AgentResourceTests(unittest.TestCase):
    def test_expected_skill_directories_have_valid_frontmatter(self):
        for name in EXPECTED_SKILLS:
            skill_path = ROOT / ".agents" / "skills" / name / "SKILL.md"
            self.assertTrue(skill_path.is_file(), str(skill_path))
            content = skill_path.read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\n"), name)
            frontmatter = content.split("---", 2)[1]
            self.assertRegex(frontmatter, r"(?m)^name:\s*[\"']?" + re.escape(name) + r"[\"']?\s*$")
            self.assertRegex(frontmatter, r"(?m)^description:\s*.+$", name)

    def test_upstream_skill_licenses_and_required_references_are_present(self):
        required = (
            ".agents/skills/frontend-design/LICENSE.txt",
            ".agents/skills/web-design-guidelines/references/command.md",
            ".agents/skills/accessibility/LICENSE.md",
            ".agents/skills/accessibility/AARAMORA-ADAPTATION.md",
            ".agents/skills/test-driven-development/LICENSE",
            ".agents/skills/test-driven-development/AARAMORA-ADAPTATION.md",
            ".agents/skills/test-driven-development/writing-good-tests.md",
            ".agents/skills/systematic-debugging/LICENSE",
            ".agents/skills/systematic-debugging/AARAMORA-ADAPTATION.md",
            ".agents/skills/systematic-debugging/root-cause-tracing.md",
            ".agents/skills/systematic-debugging/defense-in-depth.md",
            ".agents/skills/systematic-debugging/condition-based-waiting.md",
            ".agents/skills/systematic-debugging/condition-based-waiting-example.ts",
        )
        for relative in required:
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_codex_reviewer_profiles_have_required_fields_and_are_bounded(self):
        folder = ROOT / ".codex" / "agents"
        for name in CODEX_AGENTS:
            path = folder / name
            self.assertTrue(path.is_file(), str(path))
            content = path.read_text(encoding="utf-8")
            self.assertRegex(content, r'(?m)^name\s*=\s*".+"$', name)
            self.assertRegex(content, r'(?m)^description\s*=\s*".+"$', name)
            self.assertIn('developer_instructions = """', content, name)
            self.assertNotRegex(content, r"(?m)^sandbox_mode\s*=", name)
            self.assertNotRegex(content, r"(?m)^approval_policy\s*=", name)
        profiles = list(folder.glob("*.toml"))
        self.assertEqual(len(CODEX_AGENTS), len(profiles))

    def test_agent_resource_catalogue_contains_50_ranked_repositories(self):
        path = ROOT / "docs" / "AGENT_SKILLS_RESEARCH.md"
        self.assertTrue(path.is_file())
        content = path.read_text(encoding="utf-8")
        ranks = re.findall(r"(?m)^\|\s*(\d+)\s*\|", content)
        self.assertEqual([str(i) for i in range(1, 51)], ranks)
        self.assertIn("project-fit ranking", content.lower())
        self.assertIn("reference-only", content.lower())

    def test_agent_resource_readme_states_precedence_and_no_bulk_install(self):
        path = ROOT / ".agents" / "README.md"
        self.assertTrue(path.is_file())
        content = path.read_text(encoding="utf-8")
        for term in ("accessibility", "test-driven-development", "systematic-debugging",
                     "privacy-security-review", "wellbeing-content-safety",
                     "india-support-source-verification", "release-qa", "reference-only",
                     "static HTML/CSS/JavaScript"):
            self.assertIn(term.lower(), content.lower())
        self.assertIn("No plugin, MCP server, browser binary, package, SDK, server or agent runtime", content)

    def test_critical_project_boundaries_are_present_in_custom_skills(self):
        checks = {
            ".agents/skills/static-site-architecture/SKILL.md": ("static HTML", "Do not introduce React", "Do not collect"),
            ".agents/skills/privacy-security-review/SKILL.md": ("Do not add collection", "14416", "112"),
            ".agents/skills/wellbeing-content-safety/SKILL.md": ("not therapy", "14416", "112", "native-speaker review"),
            ".agents/skills/india-support-source-verification/SKILL.md": ("official source", "14416", "112"),
            ".agents/skills/release-qa/SKILL.md": ("Never claim", "browser", "reduced-motion"),
        }
        for relative, phrases in checks.items():
            content = (ROOT / relative).read_text(encoding="utf-8").lower()
            for phrase in phrases:
                self.assertIn(phrase.lower(), content, relative)

    def test_provenance_and_governance_references_exist(self):
        for relative in (
            ".agents/README.md",
            "docs/THIRD_PARTY_SKILLS.md",
            ".kiro/steering/agent-quality-workflow.md",
            ".codex/agents/README.md",
            "AGENTS.md",
            "brain.md",
            "CHANGELOG.md",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)
        third_party = (ROOT / "docs" / "THIRD_PARTY_SKILLS.md").read_text(encoding="utf-8")
        for repo in ("KreerC/ACCESSIBILITY.md", "obra/superpowers"):
            self.assertIn(repo, third_party)

if __name__ == "__main__":
    unittest.main()
