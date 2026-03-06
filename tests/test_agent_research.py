import csv
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = ROOT / "scripts" / "agent_research.py"


spec = importlib.util.spec_from_file_location("agent_research", SCRIPT_PATH)
agent_research = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = agent_research
spec.loader.exec_module(agent_research)  # type: ignore[union-attr]


class TestRatingMappings(unittest.TestCase):
    def test_l_level_l0(self):
        level = agent_research.compute_l_level(c=1, a=0, o=1, t=0, r=1, g=1)
        self.assertEqual(level, "L0")

    def test_a_level_mapping(self):
        self.assertEqual(agent_research.compute_a_level("chat", "chat assistant"), "A0")
        self.assertEqual(agent_research.compute_a_level("search", "answer engine"), "A1")
        self.assertEqual(agent_research.compute_a_level("coding", "code completion"), "A2")
        self.assertEqual(agent_research.compute_a_level("workflow_automation", "runs actions"), "A3")
        self.assertEqual(agent_research.compute_a_level("enterprise_platform", "policy controls"), "A4")
        self.assertEqual(agent_research.compute_a_level("autonomous_system", "preview with user oversight"), "A4")

    def test_public_oss_caps_at_l2(self):
        level, note = agent_research.compute_public_l_level(
            repo_full_name="openclaw/openclaw",
            repo_name="openclaw/openclaw",
            description="Personal AI assistant with browser and sandbox execution",
            project_kind="application",
            topics=["assistant", "automation"],
            readme_text="OpenClaw is a personal AI assistant with browser execution, local sandboxing, and dynamic tool use.",
            c=4,
            a=4,
            o=2,
            t=2,
            r=4,
            g=1,
        )
        self.assertEqual(level, "L2")
        self.assertIn("near-L3", note)

    def test_known_coding_agents_are_l2(self):
        for repo_full_name, description in [
            ("openai/codex", "Coding agent that runs locally in your terminal"),
            ("anthropics/claude-code", "Agentic coding tool that executes routine tasks in the terminal"),
        ]:
            level, _ = agent_research.compute_public_l_level(
                repo_full_name=repo_full_name,
                repo_name=repo_full_name,
                description=description,
                project_kind="application",
                topics=["agent", "coding"],
                readme_text=description,
                c=3,
                a=3,
                o=1,
                t=1,
                r=3,
                g=1,
            )
            self.assertEqual(level, "L2")

    def test_closed_catalog_includes_hkgai_and_hkchat(self):
        companies = {item["name"]: item for item in agent_research.COMPANY_CATALOG}
        self.assertIn("HKGAI", companies)
        products = {product["name"] for product in companies["HKGAI"]["products"]}
        self.assertIn("HKChat", products)
        self.assertIn("HKGAI V1", products)


class TestValidation(unittest.TestCase):
    def test_validate_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            oss_path = tmpdir / "oss.csv"
            prod_path = tmpdir / "products.csv"

            with oss_path.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "repo_id",
                        "repo_full_name",
                        "repo_url",
                        "description",
                        "stars",
                        "forks",
                        "language",
                        "topics",
                        "project_kind",
                        "evidence_urls",
                        "c",
                        "a",
                        "o",
                        "t",
                        "r",
                        "g",
                        "l_level",
                        "score_confidence",
                        "snapshot_date",
                    ],
                )
                writer.writeheader()
                writer.writerow(
                    {
                        "repo_id": "1",
                        "repo_full_name": "org/repo",
                        "repo_url": "https://github.com/org/repo",
                        "description": "agent framework",
                        "stars": "500",
                        "forks": "1",
                        "language": "Python",
                        "topics": "agent,framework",
                        "project_kind": "framework",
                        "evidence_urls": "https://github.com/org/repo",
                        "c": "3",
                        "a": "2",
                        "o": "2",
                        "t": "2",
                        "r": "3",
                        "g": "1",
                        "l_level": "L2",
                        "score_confidence": "medium",
                        "snapshot_date": "2026-03-06",
                    }
                )

            with prod_path.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        "company_name",
                        "company_region",
                        "product_name",
                        "product_url",
                        "product_type",
                        "a_level",
                        "a_level_reason",
                        "evidence_urls",
                        "snapshot_date",
                    ],
                )
                writer.writeheader()
                writer.writerow(
                    {
                        "company_name": "OpenAI",
                        "company_region": "US",
                        "product_name": "ChatGPT",
                        "product_url": "https://chatgpt.com",
                        "product_type": "chat",
                        "a_level": "A0",
                        "a_level_reason": "chat",
                        "evidence_urls": "https://openai.com/chatgpt",
                        "snapshot_date": "2026-03-06",
                    }
                )
                writer.writerow(
                    {
                        "company_name": "Zhipu AI",
                        "company_region": "CN",
                        "product_name": "AutoGLM",
                        "product_url": "https://example.com/cn",
                        "product_type": "workflow_automation",
                        "a_level": "A3",
                        "a_level_reason": "agent",
                        "evidence_urls": "https://example.com/cn",
                        "snapshot_date": "2026-03-06",
                    }
                )
                writer.writerow(
                    {
                        "company_name": "Mistral",
                        "company_region": "EU",
                        "product_name": "Le Chat",
                        "product_url": "https://chat.mistral.ai",
                        "product_type": "chat",
                        "a_level": "A0",
                        "a_level_reason": "chat",
                        "evidence_urls": "https://mistral.ai",
                        "snapshot_date": "2026-03-06",
                    }
                )
                writer.writerow(
                    {
                        "company_name": "Cohere",
                        "company_region": "CA",
                        "product_name": "Coral",
                        "product_url": "https://cohere.com",
                        "product_type": "enterprise_platform",
                        "a_level": "A4",
                        "a_level_reason": "platform",
                        "evidence_urls": "https://cohere.com",
                        "snapshot_date": "2026-03-06",
                    }
                )

            result = agent_research.validate_csvs(oss_path, prod_path)
            self.assertTrue(result["ok"])


if __name__ == "__main__":
    unittest.main()
