"""Profile structure checks; not verification of research claims."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
README_EN = (ROOT / "README.en.md").read_text(encoding="utf-8")
MOON = (ROOT / "assets" / "moon.svg").read_text(encoding="utf-8")
GENERATOR = (ROOT / "scripts" / "generate_moon.py").read_text(encoding="utf-8")


class TestStructure(unittest.TestCase):
    def test_section_order(self):
        sections = ("## 🧠 01 / Models", "## 🤖 02 / Agents", "## 🧭 Research Philosophy")
        for text in (README, README_EN):
            self.assertEqual(re.findall(r"^## .+$", text, re.M), list(sections))
            self.assertIn("Model Research · Agent Systems", text)

    def test_language_navigation_only(self):
        for text, target in ((README, "README.en.md"), (README_EN, "README.md")):
            self.assertEqual(re.findall(r"\[[^\]]+\]\(([^)]+)\)", text), [target])
            self.assertNotIn("https://github.com/", text)
            self.assertNotIn("Selected Projects", text)
            self.assertNotIn("代表项目", text)

    def test_creed_and_focus(self):
        self.assertIn("生命会自己寻求出路", README)
        self.assertIn("Life finds a way", README_EN)
        self.assertIn("用证据修正判断", README)
        self.assertIn("revise judgments with evidence", README_EN)

    def test_text_and_emoji_only(self):
        for text in (README, README_EN):
            self.assertLessEqual(len(text.encode("utf-8")), 4096)
            self.assertNotIn("![", text)
            self.assertNotIn("<img", text)
            self.assertNotIn("<picture", text)
            self.assertNotIn(".svg", text)
            for mark in ("🧠", "🤖", "🧭", "🎯", "🔄", "🔬", "🌱"):
                self.assertIn(mark, text)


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
