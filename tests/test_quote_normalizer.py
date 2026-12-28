import csv
import json
import unittest
from pathlib import Path

from tools.quote_normalizer import normalize_quotes, render_output

ROOT = Path(__file__).resolve().parent.parent


class TestQuoteNormalizer(unittest.TestCase):
    def setUp(self) -> None:
        with (ROOT / "examples" / "sample_quotes.csv").open("r", encoding="utf-8", newline="") as f:
            self.rows = list(csv.DictReader(f))

    def test_normalization_ranks_cheapest_landed_first(self) -> None:
        quotes = normalize_quotes(self.rows, target_currency="USD", lang="en")
        self.assertEqual(len(quotes), 4)
        self.assertEqual(quotes[0].delta_vs_best_pct, 0.0)
        for i in range(len(quotes) - 1):
            self.assertLessEqual(quotes[i].landed_unit_cost, quotes[i + 1].landed_unit_cost)

    def test_exw_and_missing_compliance_flags(self) -> None:
        quotes = normalize_quotes(self.rows, target_currency="EUR", lang="de")
        gamma = next(q for q in quotes if "Gamma" in q.supplier)
        self.assertTrue(any("EXW" in f for f in gamma.flags))
        self.assertTrue(any("3.1" in f for f in gamma.flags))
        self.assertTrue(any("CBAM" in f for f in gamma.flags))
        alpha = next(q for q in quotes if "Alpha" in q.supplier)
        self.assertEqual(alpha.flags, ["Vollständig"])

    def test_all_languages_and_formats_render_cleanly(self) -> None:
        for lang in ("en", "zh", "de", "es"):
            quotes = normalize_quotes(self.rows, target_currency="USD", lang=lang)
            for fmt in ("table", "markdown", "json", "csv"):
                out = render_output(quotes, fmt=fmt, lang=lang)
                self.assertTrue(len(out) > 40)
                if fmt == "json":
                    parsed = json.loads(out)
                    self.assertEqual(len(parsed), 4)

    def test_four_language_playbooks_and_workbooks_exist(self) -> None:
        required = [
            "README.md", "README.zh-CN.md", "README.de.md", "README.es.md",
            "LICENSE", "CITATION.cff", "CHANGELOG.md", "llms.txt",
            "templates/supplier-quote-comparison-en.xlsx",
            "templates/supplier-quote-comparison-zh-CN.xlsx",
            "templates/supplier-quote-comparison-de.xlsx",
            "templates/supplier-quote-comparison-es.xlsx",
        ]
        for folder in (
            "01-factory-verification-and-audit",
            "02-eu-2027-cbam-and-battery-passport",
            "03-incoterms-and-2027-lead-time-calendar",
            "04-sector-sourcing-brief-templates",
        ):
            for suffix in ("README.md", "README.zh-CN.md", "README.de.md", "README.es.md"):
                required.append(f"playbooks/{folder}/{suffix}")
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"Missing required file: {rel}")


if __name__ == "__main__":
    unittest.main()
