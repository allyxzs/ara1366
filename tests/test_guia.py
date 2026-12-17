import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from guia_festas.core import guide, demo_data, chart_svg, score_festival
from guia_festas.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestGuide(unittest.TestCase):
    def test_demo_route(self):
        s = guide(demo_data())
        self.assertEqual(s["count"], 7)
        self.assertLessEqual(s["days_used"], 7)
        names = [f["name"] for f in s["route"]]
        self.assertIn("São João do Vale", names)
        # chronological order
        keys = [(f["month"], f["day"]) for f in s["route"]]
        self.assertEqual(keys, sorted(keys))

    def test_scoring(self):
        f = {"month": 6, "appeal": 10, "tags": ["music", "food", "dance"]}
        self.assertEqual(score_festival(f, 6, {"music", "food"}), 60 + 24 + 16)
        f2 = {"month": 9, "appeal": 5, "tags": []}
        self.assertEqual(score_festival(f2, 6, {"music"}), 30)
        f3 = {"month": 7, "appeal": 5, "tags": ["music"]}
        self.assertEqual(score_festival(f3, 6, {"music"}), 30 + 12 + 8)

    def test_route_fits_days_and_cost(self):
        data = demo_data()
        data["days"] = 3
        s = guide(data)
        self.assertLessEqual(s["days_used"], 3)
        self.assertAlmostEqual(s["total_cost"],
                               sum(f["cost"] for f in s["route"]))

    def test_stories_trilingual(self):
        s = guide(demo_data())
        for f in s["festivals"]:
            for lang in ("en", "pt", "es"):
                self.assertTrue(f["story"][lang].strip())

    def test_validation(self):
        with self.assertRaises(ValueError):
            guide({"month": 13, "days": 3, "festivals": [{}]})
        with self.assertRaises(ValueError):
            guide({"month": 6, "days": 3, "festivals": []})
        bad = demo_data()
        bad["festivals"][0]["appeal"] = 11
        with self.assertRaises(ValueError):
            guide(bad)

    def test_chart_deterministic(self):
        a = chart_svg()
        self.assertEqual(a, chart_svg())
        self.assertTrue(a.startswith("<svg"))
        self.assertIn("São João do Vale", a)


class TestI18n(unittest.TestCase):
    def test_page_dictionaries_equivalent(self):
        start = PAGE.index('id="i18n-data"')
        rest = PAGE[start:]
        data = json.loads(rest[rest.index(">") + 1:rest.index("</script>")])
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        self.assertEqual(sorted(data["pt"]), sorted(data["en"]))
        self.assertEqual(sorted(data["es"]), sorted(data["en"]))
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
            for v in data[lang].values():
                self.assertTrue(v.strip())
        self.assertIn('localStorage.getItem("ara1366-lang") || "en"', PAGE)
        self.assertIn('localStorage.setItem("ara1366-lang"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        self.assertNotIn("https://cdn", PAGE)

    def test_readmes_link_each_other(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                if other != f:
                    self.assertIn(other, text[:1200], f"{f} links {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:13660", text)


if __name__ == "__main__":
    unittest.main()
