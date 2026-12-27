"""Checks that the skill's own files are complete. Run with: python -m unittest discover tests"""
import re
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "top-team"


def read(path):
    return path.read_text(encoding="utf-8")


class SkillFiles(unittest.TestCase):
    def test_header_is_valid(self):
        head = re.match(r"---\n(.*?)\n---\n", read(SKILL / "SKILL.md"), re.S).group(1)
        fields = dict(line.split(": ", 1) for line in head.splitlines())
        self.assertEqual(fields["name"], "top-team")
        self.assertLessEqual(len(fields["description"]), 1024)
        self.assertNotIn(": ", fields["description"])
        self.assertNotIn(" #", fields["description"])

    def test_every_file_mentioned_exists(self):
        for doc in SKILL.rglob("*.md"):
            for name in re.findall(r"`((?:references|scripts|mindsets)/[\w./-]*)`", read(doc)):
                base = SKILL / "references" if name.startswith("mindsets/") else SKILL
                self.assertTrue((base / name).exists(), f"{doc.name} mentions {name}")


class WaysOfThinking(unittest.TestCase):
    def test_each_one_is_complete_and_listed(self):
        files = sorted((SKILL / "references" / "mindsets").glob("*.md"))
        self.assertTrue(files)
        index = read(SKILL / "references" / "mindset.md")
        for path in files:
            with self.subTest(path.name):
                text = read(path)
                self.assertIn(f"mindsets/{path.name}", index)
                for part in ("In one line: ", "Source: ", "## Left out"):
                    self.assertIn(part, text)
                principles = re.findall(r"^## \d+\. .*?(?=^## |\Z)", text, re.S | re.M)
                self.assertTrue(3 <= len(principles) <= 7, len(principles))
                for principle in principles:
                    for part in ("From: ", "We do: ", "We don't: ", "Visible when: "):
                        self.assertIn("\n" + part, principle)


if __name__ == "__main__":
    unittest.main()
