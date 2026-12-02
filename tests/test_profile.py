"""Profile structure checks; not verification of research claims."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
README_EN = (ROOT / "README.en.md").read_text(encoding="utf-8")
MOON = (ROOT / "assets" / "moon.svg").read_text(encoding="utf-8")
GENERATOR = (ROOT / "scripts" / "generate_moon.py").read_text(encoding="utf-8")
PREFIX = "https://github.com/Anhao1314/"
REPOS = {
    "ClaimLedger", "defect-fix-acceptance-agent", "evidence-deep-research",
    "go2w-locomotion", "g1-mission-runtime", "flowcredit",
    "EvidenceRun-Durable-Research-Agent", "RL-Sentinel", "lastgreen",
    "life-finds-a-way",
}
ARCHIVE = PREFIX + "Anhao1314/blob/0136cee28cb6978315e4f296aa80d35f12274ed1/"

class TestStructure(unittest.TestCase):
    def test_section_order(self):
        for text, sections in (
            (README, ("## 研究与构建", "## 代表项目", "## 我相信")),
            (README_EN, ("## Research & Building", "## Selected Projects", "## What I Believe")),
        ):
            indices = [text.index(s) for s in sections]
            self.assertEqual(indices, sorted(indices))

    def test_project_parity_and_links(self):
        for text in (README, README_EN):
            links = set(re.findall(re.escape(PREFIX) + r"([A-Za-z0-9_.-]+)\)", text))
            self.assertEqual(links, REPOS)
            self.assertEqual(len(re.findall(r"^\| \[", text, re.M)), 6)

    def test_language_navigation(self):
        self.assertIn("[English](README.en.md)", README)
        self.assertIn("[中文](README.md)", README_EN)

    def test_creed_and_scope(self):
        self.assertIn("生命会自己寻求出路", README)
        self.assertIn("真实证据决定保留什么", README)
        self.assertIn("Life finds a way", README_EN)
        self.assertIn("Real evidence decides what survives", README_EN)
        self.assertIn("不代表能力已经全部验证", README)
        self.assertIn("not claims of fully validated capabilities", README_EN)

    def test_historical_evidence_preserved(self):
        self.assertIn(ARCHIVE + "README.md", README)
        self.assertIn(ARCHIVE + "README.en.md", README_EN)

    def test_text_first(self):
        for text in (README, README_EN):
            self.assertLessEqual(len(text.encode("utf-8")), 8192)
            self.assertNotIn("![", text)
            self.assertNotIn("<img", text)
            self.assertIn("](assets/moon.svg)", text)

class TestMoonBoard(unittest.TestCase):
    def test_board_content(self):
        for mark in ("🟡", "⚪", "❌", "OBSERVATION LOG", "月龄"):
            self.assertIn(mark, MOON)
        self.assertLessEqual(len(MOON.encode("utf-8")), 32768)

    def test_generator_computes_real_phase(self):
        for token in ("SYNODIC", "math.cos", "REF_NEW_MOON"):
            self.assertIn(token, GENERATOR)

    def test_workflow_redraws_daily(self):
        wf = (ROOT / ".github" / "workflows" / "moon.yml").read_text(encoding="utf-8")
        self.assertIn("cron:", wf)
        self.assertIn("generate_moon.py", wf)

if __name__ == "__main__":
    unittest.main(verbosity=2)
