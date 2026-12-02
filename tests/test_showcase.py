"""Checks for the showcase repository: links, images, translations, privacy.

Run with: python -m unittest discover -s tests -v
Standard library only.
"""
import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = {"en": ROOT / "README.md", "fr": ROOT / "README.fr.md"}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SRC_RE = re.compile(r'(?:src|href)="([^"]+)"')


def tracked_files():
    out = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    return [ROOT / p for p in out.splitlines() if p]


def local_targets(text):
    targets = LINK_RE.findall(text) + SRC_RE.findall(text)
    for t in targets:
        if re.match(r"^[a-z]+:", t) or t.startswith("#"):
            continue
        yield t.split("#", 1)[0]


def headings(text):
    return [l for l in text.splitlines() if re.match(r"^#{1,6} ", l)]


class TestReadmes(unittest.TestCase):
    def test_local_links_and_images_exist(self):
        for lang, path in READMES.items():
            for target in local_targets(path.read_text(encoding="utf-8")):
                with self.subTest(readme=lang, target=target):
                    self.assertTrue((ROOT / target).exists(), f"missing {target}")

    def test_translations_have_same_structure(self):
        en = READMES["en"].read_text(encoding="utf-8")
        fr = READMES["fr"].read_text(encoding="utf-8")
        self.assertEqual(len(headings(en)), len(headings(fr)), "heading count differs")
        img = re.compile(r"!\[|<img ")
        self.assertEqual(len(img.findall(en)), len(img.findall(fr)), "image count differs")
        ext = re.compile(r"\]\((https?://[^)\s]+)\)")
        self.assertEqual(len(ext.findall(en)), len(ext.findall(fr)), "external link count differs")

    def test_language_switcher(self):
        self.assertIn("(README.fr.md)", READMES["en"].read_text(encoding="utf-8"))
        self.assertIn("(README.md)", READMES["fr"].read_text(encoding="utf-8"))

    def test_french_punctuation_uses_non_breaking_spaces(self):
        fr = READMES["fr"].read_text(encoding="utf-8")
        prose = re.sub(r"`[^`]*`|\([^)]*\)", "", fr)
        self.assertNotRegex(prose, r" [;:!?](\s|$)")

    def test_images_have_alt_text(self):
        for lang, path in READMES.items():
            for alt in re.findall(r"!\[([^\]]*)\]", path.read_text(encoding="utf-8")):
                with self.subTest(readme=lang):
                    self.assertGreater(len(alt.strip()), 10)


class TestAssets(unittest.TestCase):
    def test_svgs_are_valid_and_titled(self):
        for svg in ROOT.glob("docs/**/*.svg"):
            with self.subTest(svg=svg.name):
                tree = ET.parse(svg)
                ns = "{http://www.w3.org/2000/svg}"
                self.assertIsNotNone(tree.getroot().find(f"{ns}title"))

    def test_images_are_reasonably_small(self):
        for img in ROOT.glob("docs/**/*"):
            if img.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}:
                with self.subTest(image=img.name):
                    self.assertLess(img.stat().st_size, 1_000_000)


class TestPrivacy(unittest.TestCase):
    PATTERNS = {
        "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
        "ipv4": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "local path": re.compile(r"(/home/[a-z]|/Users/[A-Za-z]|[A-Z]:\\\\Users)"),
        "secret": re.compile(r"(sk-ant-|sk-[A-Za-z0-9]{20}|ghp_[A-Za-z0-9]{20}|AKIA[0-9A-Z]{16})"),
        "forbidden name": re.compile(r"\bdell\b", re.IGNORECASE),
    }
    TEXT_SUFFIXES = {".md", ".svg", ".json", ".yml", ".yaml", ".txt", ".py", ""}

    def test_no_private_data_in_tracked_text_files(self):
        for path in tracked_files():
            if path.suffix.lower() not in self.TEXT_SUFFIXES or not path.is_file():
                continue
            if path.name == "test_showcase.py":
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for label, pattern in self.PATTERNS.items():
                with self.subTest(file=str(path.relative_to(ROOT)), check=label):
                    self.assertIsNone(pattern.search(text), f"{label} found")


if __name__ == "__main__":
    unittest.main()
