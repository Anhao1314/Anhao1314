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
    def test_bilingual_navigation_and_sources(self):
        links = []
        for text, target in ((README, "README.en.md"), (README_EN, "README.md")):
            urls = re.findall(r"\[[^]]+\]\(([^)]+)\)", text)
            self.assertEqual(urls[0], target)
            self.assertTrue(all(url.startswith("https://github.com/") for url in urls[1:]))
            links.append(set(urls[1:]))
        self.assertSetEqual(*links)

    def test_sections_and_projects(self):
        for text in (README, README_EN):
            self.assertEqual(re.findall(r"^## (\S+)", text, re.M), ["🔭", "🧵", "💭"])
            self.assertEqual(re.findall(r"^### \[([^]]+)\]", text, re.M),
                             ["FCode", "ClaimLedger", "FlowCredit"])
            self.assertIn("pydantic/pydantic-ai/issues/18340#issuecomment-7777040181", text)
            self.assertIn("pydantic/pydantic-ai/pull/18478", text)
            self.assertIn("Life finds a way", text)
            self.assertLessEqual(len(text.encode("utf-8")), 4096)

    def test_banner_is_local_and_accessible(self):
        from xml.etree import ElementTree
        path = "assets/observatory.svg"
        for text in (README, README_EN):
            self.assertEqual(text.count("<img "), 1)
            self.assertIn(f'src="{path}"', text)
            self.assertRegex(text, r'alt="Eason[^"]+"')
        root = ElementTree.parse(ROOT / path).getroot()
        self.assertTrue(root.tag.endswith("}svg"))
        self.assertIn("viewBox", root.attrib)
        for node in root.iter():
            self.assertNotIn(node.tag.split("}")[-1], {"script", "foreignObject"})
            for key, value in node.attrib.items():
                if key.endswith("href"):
                    self.assertTrue(value.startswith("#"))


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
