"""Check English text across the lecture and duplex exporters."""
import json
import tempfile
import unittest
from pathlib import Path

from docx import Document

import build_cheatsheet as duplex
import render_cheatsheet as notes
import render_latex
from check_cheatsheet import norm
from english import HAN
from equations import expression


class EnglishTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name, "input.json")
        self.output = Path(temp.name, "notes.docx")
        self.qa = {
            "question": "Why cache results?",
            "answer": "[Benefit] A [[cache]] saves repeated work.",
            "priority": "high",
        }
        self.lecture = {
            "title": "Review",
            "sections": [{"heading": "Caching", "items": [self.qa]}],
        }
        self.concept = {
            "id": "C1", "section": "C", "kind": "concept", "title": "Caching",
            "en": ["Keep a copy.", "Reuse the result."],
        }
        self.sheet = {
            "title": "Review", "sections": {"C": "Concepts"}, "items": [self.concept],
        }

    def save(self, data):
        self.source.write_text(json.dumps(data), encoding="utf-8")
        return self.source

    def test_english_lecture_and_legend(self):
        notes.create(self.lecture, self.output)
        paragraphs = Document(self.output).paragraphs
        text = "\n".join(p.text for p in paragraphs)
        self.assertNotRegex(text, HAN)
        self.assertIn("Core topics", text)
        self.assertIn("Q01. Why cache results?", text)
        self.assertEqual(paragraphs[-1].text, "[Benefit] A cache saves repeated work.")
        self.assertEqual(str(paragraphs[-1].runs[2].font.color.rgb), notes.INDEX)
        tex = render_latex.render(self.save(self.lecture))
        self.assertIn(r"\heading{[Benefit]}", tex)
        self.assertIn(r"\indexword{cache}", tex)
        self.assertNotRegex(tex, HAN)

    def test_plain_answers_and_malformed_markers(self):
        self.qa["answer"] = "Reuse the previous result."
        notes.validate(self.lecture)
        for answer in ("[Benefit]", "[[cache]", "[ ] No label.", "[[ ]] Empty term."):
            with self.subTest(answer=answer), self.assertRaises(ValueError):
                self.qa["answer"] = answer
                notes.validate(self.lecture)

    def test_legacy_translation_never_enters_output(self):
        self.concept["zh"] = "\u4e2d\u6587"
        data = duplex.read_data(self.save(self.sheet))
        duplex.build(data, self.output)
        text = Document(self.output).paragraphs[-1].text
        self.assertEqual(text, "C1 Caching — Keep a copy. Reuse the result.")
        tex = render_latex.render(self.source)
        self.assertNotRegex(tex, HAN)
        self.assertIn("Keep a copy. Reuse the result.", tex)

    def test_reject_untranslated_visible_fields(self):
        for obj, field in [(self.lecture, "title"), (self.lecture["sections"][0], "heading"),
                           (self.qa, "question"), (self.qa, "answer")]:
            old = obj[field]
            obj[field] += "\u4e2d"
            with self.subTest(field=field), self.assertRaises(ValueError):
                notes.validate(self.lecture)
            obj[field] = old
        self.concept["en"][0] += "\u4e2d"
        with self.assertRaises(ValueError):
            duplex.read_data(self.save(self.sheet))
        with self.assertRaises(ValueError):
            render_latex.render(self.source)
        with self.assertRaises(ValueError):
            expression({"latex": "x+\\text{\u4e2d}"})

    def test_pdf_math_font_variants(self):
        self.assertEqual(norm("𝑝=𝑘\n𝑛"), norm("p=kn"))
        self.assertNotEqual(norm("𝑝=𝑘\n𝑛"), norm("p=km"))
