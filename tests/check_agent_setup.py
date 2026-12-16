"""Repository checks for project-local Codex skills, agents and book taxonomy."""
from pathlib import Path
import ast
import json
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]


class AgentInstallationChecks(unittest.TestCase):
    def test_codex_project_guidance_and_skill_discovery_paths_exist(self):
        self.assertTrue((ROOT / "AGENTS.md").is_file())
        skill_roots = (
            "frontend-design",
            "ui-ux-pro-max",
            "web-design-guidelines",
            "book-catalogue-research",
            "book-cover-provenance",
            "reading-library-qa",
            "aaramora-seo-aeo-geo",
        )
        for name in skill_roots:
            path = ROOT / ".agents" / "skills" / name / "SKILL.md"
            with self.subTest(skill=name):
                self.assertTrue(path.is_file(), f"Missing Codex skill: {path}")
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                self.assertIn("name:", text.split("---", 2)[1])
                self.assertIn("description:", text.split("---", 2)[1])

    def test_upstream_skill_licenses_and_provenance_are_preserved(self):
        self.assertTrue((ROOT / ".agents/skills/frontend-design/LICENSE.txt").is_file())
        self.assertTrue((ROOT / ".agents/skills/ui-ux-pro-max/LICENSE").is_file())
        self.assertTrue((ROOT / ".agents/skills/web-design-guidelines/LICENSE").is_file())
        for path in (
            ".agents/skills/ui-ux-pro-max/UPSTREAM.md",
            ".agents/skills/ui-ux-pro-max/LOCAL-INSTALL.md",
            ".agents/skills/web-design-guidelines/UPSTREAM.md",
        ):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())

    def test_ui_ux_pro_max_partial_install_has_expected_layout(self):
        base = ROOT / ".agents/skills/ui-ux-pro-max"
        for rel in (
            "scripts/search.py",
            "scripts/core.py",
            "scripts/design_system.py",
            "scripts/reasoning_contract.py",
            "scripts/preview.py",
            "data/app-interface.csv",
            "data/charts.csv",
            "data/colors.csv",
            "data/icons.csv",
            "data/landing.csv",
            "data/motion.csv",
            "data/products.csv",
            "data/react-performance.csv",
            "data/styles.csv",
            "data/typography.csv",
            "data/ui-reasoning.csv",
            "data/ux-guidelines.csv",
            "data/stacks/html-tailwind.csv",
            "references/pro-rules.md",
            "references/quick-reference.md",
        ):
            with self.subTest(path=rel):
                self.assertTrue((base / rel).is_file(), f"Missing UI UX Pro Max file: {rel}")
        self.assertFalse((base / "data/google-fonts.csv").exists())
        local_notes = (base / "LOCAL-INSTALL.md").read_text(encoding="utf-8")
        self.assertIn("must not be used as an implementation recommendation", local_notes)
        self.assertIn("Google Fonts catalogue", local_notes)

    def test_codex_subagents_are_valid_read_only_toml_configs(self):
        expected = {
            "book-catalogue-researcher.toml": "book_catalogue_researcher",
            "book-cover-curator.toml": "book_cover_curator",
            "reading-library-design-reviewer.toml": "reading_library_design_reviewer",
            "reading-library-quality-gate.toml": "reading_library_quality_gate",
            "aaramora-discoverability-auditor.toml": "aaramora_discoverability_auditor",
        }
        for filename, name in expected.items():
            path = ROOT / ".codex" / "agents" / filename
            with self.subTest(agent=name):
                self.assertTrue(path.is_file())
                config = tomllib.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(name, config.get("name"))
                self.assertTrue(config.get("description"))
                self.assertTrue(config.get("developer_instructions"))
                self.assertEqual("read-only", config.get("sandbox_mode"))

    def test_github_copilot_agent_profiles_are_present_separately(self):
        expected = (
            "book-catalogue-researcher.agent.md",
            "book-cover-curator.agent.md",
            "reading-library-design-reviewer.agent.md",
            "reading-library-quality-gate.agent.md",
            "aaramora-discoverability-auditor.agent.md",
        )
        for filename in expected:
            with self.subTest(filename=filename):
                self.assertTrue((ROOT / ".github" / "agents" / filename).is_file())

    def test_book_benchmark_taxonomy_and_cover_policy_documents_exist(self):
        for path in (
            "docs/BOOK_WEBSITE_BENCHMARK.md",
            "docs/BOOK_CATALOGUE_TAXONOMY.md",
            "docs/COVER_IMAGE_SOURCE_STRATEGY.md",
            "docs/AGENT_SKILLS.md",
            "docs/SEO_AEO_GEO_STRATEGY.md",
        ):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())

    def test_taxonomy_json_is_separate_and_not_applied_to_existing_records(self):
        taxonomy = json.loads(
            (ROOT / "data/reading-library-taxonomy.json").read_text(encoding="utf-8")
        )
        catalogue = json.loads((ROOT / "data/library.json").read_text(encoding="utf-8"))
        self.assertEqual("proposed_not_mapped_to_existing_records", taxonomy["status"])
        self.assertEqual(49, len(catalogue["records"]))
        self.assertEqual(49, len({record["id"] for record in catalogue["records"]}))
        tradition_ids = {item["id"] for item in taxonomy["traditions"]}
        self.assertTrue({"hindu", "buddhist", "jain", "sikh", "islamic", "christian", "jewish"} <= tradition_ids)
        self.assertIn("languages", taxonomy["recommendedRecordFields"]["classification"])
        self.assertIn("scripts", taxonomy["recommendedRecordFields"]["classification"])
        self.assertIn("edition", taxonomy["recommendedRecordFields"])
        self.assertIn("access", taxonomy["recommendedRecordFields"])
        self.assertIn("rights", taxonomy["recommendedRecordFields"])


    def test_discoverability_skill_and_agent_preserve_safety_boundaries(self):
        skill = (ROOT / ".agents/skills/aaramora-seo-aeo-geo/SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("noindex", skill)
        self.assertIn("never invent", skill)
        self.assertIn("14416", skill)
        self.assertIn("112", skill)
        agent = tomllib.loads((ROOT / ".codex/agents/aaramora-discoverability-auditor.toml").read_text(encoding="utf-8"))
        self.assertEqual("read-only", agent.get("sandbox_mode"))

    def test_installed_ui_ux_pro_max_scripts_are_valid_python(self):
        base = ROOT / ".agents/skills/ui-ux-pro-max/scripts"
        for filename in (
            "search.py", "core.py", "design_system.py",
            "reasoning_contract.py", "preview.py",
        ):
            path = base / filename
            with self.subTest(script=filename):
                ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

    def test_book_benchmark_has_india_and_international_sources_and_scraping_policy(self):
        benchmark = (ROOT / "docs/BOOK_WEBSITE_BENCHMARK.md").read_text(encoding="utf-8")
        for source in (
            "Bookshop.org", "Barnes & Noble", "ThriftBooks", "Daunt Books",
            "Fitzcarraldo Editions", "Strand Book Store", "Open Library",
            "Google Books API", "Internet Archive", "Gita Press",
            "Ramakrishna Math Pune", "Ramakrishna Mission",
            "Crossword India", "BooksWagon India", "IndCat", "WorldCat",
        ):
            with self.subTest(source=source):
                self.assertIn(source, benchmark)
        self.assertIn("do not crawl the open library covers api", benchmark.lower())
        self.assertIn("not a ranking", benchmark.lower())
        self.assertIn("not permission to copy", benchmark.lower())

if __name__ == "__main__":
    unittest.main()
