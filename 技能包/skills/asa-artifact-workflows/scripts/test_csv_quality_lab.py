"""Observable data and output behavior for the original CSV exercise."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from csv_quality_lab import analyze_csv, render_html, demo, DEMO_CSV, MAX_BYTES


HEADER = "record_id,label,amount,unit\n"


class QualityTests(unittest.TestCase):
    def test_exact_subtotal_and_reordered_columns(self):
        report = analyze_csv("unit,amount,label,record_id\n元,0.10,甲,a\n元,0.20,乙,b\n")
        self.assertEqual(report["valid_subtotal"], "0.30")
        self.assertTrue(report["complete"])
        self.assertEqual(report["accepted_records"], [1, 2])

    def test_duplicate_id_excludes_all_members(self):
        report = analyze_csv(HEADER + "a,甲,5,元\na,乙,8,元\nb,丙,2,元\n")
        self.assertEqual(report["rejected_records"], [1, 2])
        self.assertEqual(report["valid_subtotal"], "2.00")
        self.assertFalse(report["complete"])

    def test_missing_amount_does_not_become_zero(self):
        report = analyze_csv(HEADER + "a,甲,,元\nb,乙,9,元\n")
        self.assertEqual(report["valid_subtotal"], "9.00")
        self.assertEqual(report["rejected_records"], [1])
        self.assertIn({"code": "missing_value", "record": 1, "field": "amount", "severity": "error"}, report["issues"])

    def test_unknown_unit_is_not_auto_converted(self):
        report = analyze_csv(HEADER + "a,甲,199,分\nb,乙,1,元\n")
        self.assertEqual(report["valid_subtotal"], "1.00")
        self.assertEqual(report["rows"][0]["values"]["amount"], "199")

    def test_nonfinite_negative_and_overprecision_rejected(self):
        for value in ("NaN", "Infinity", "-1", "0.001", "1e3", "1,000"):
            with self.subTest(value=value):
                report = analyze_csv(HEADER + f'a,甲,"{value}",元\n')
                self.assertEqual(report["rejected_records"], [1])
                self.assertEqual(report["valid_subtotal"], "0.00")

    def test_large_money_amount_is_exact(self):
        value = "1" + "0" * 40 + ".99"
        report = analyze_csv(HEADER + f"a,甲,{value},元\nb,乙,0.01,元\n")
        self.assertEqual(report["valid_subtotal"], "1" + "0" * 39 + "1.00")

    def test_malformed_row_not_accepted(self):
        report = analyze_csv(HEADER + "a,甲,1,元,unexpected\nb,乙,2,元\n")
        self.assertEqual(report["valid_subtotal"], "2.00")
        self.assertEqual(report["rejected_records"], [1])

    def test_unclosed_quote_marks_incomplete(self):
        report = analyze_csv(HEADER + 'a,"unfinished')
        self.assertEqual(report["status"], "failed")
        self.assertTrue(any(issue["code"] == "malformed_csv" for issue in report["issues"]))

    def test_bad_schema_does_not_report_total(self):
        for text in ("id,label,amount,unit\na,甲,1,元\n", "record_id,label,amount,amount\na,甲,1,1\n", ""):
            with self.subTest(text=text):
                report = analyze_csv(text)
                self.assertIsNone(report["valid_subtotal"])
                self.assertFalse(report["complete"])

    def test_formula_text_warned_and_html_escaped(self):
        report = analyze_csv(HEADER + "a,<script>alert(1)</script>,1,元\nb,=1+1,2,元\n")
        self.assertEqual(report["valid_subtotal"], "3.00")
        self.assertEqual(report["warning_count"], 1)
        output = render_html(report)
        self.assertNotIn("<script>", output)
        self.assertIn("&lt;script&gt;", output)

    def test_quoted_newline_preserves_label_and_record_number(self):
        report = analyze_csv(HEADER + 'a,"第一行\n第二行",1,元\n')
        self.assertEqual(report["row_count"], 1)
        self.assertEqual(report["rows"][0]["csv_end_line"], 3)
        self.assertTrue(report["complete"])

    def test_size_limit_rejected(self):
        with self.assertRaises(ValueError):
            analyze_csv("x" * (MAX_BYTES + 1))

    def test_header_only_dataset_is_incomplete(self):
        report = analyze_csv(HEADER)
        self.assertFalse(report["complete"])
        self.assertTrue(any(item["code"] == "empty_dataset" for item in report["issues"]))

    def test_missing_id_label_and_unit_rejected(self):
        report = analyze_csv(HEADER + ",甲,1,元\na,,2,元\nb,乙,3,\n")
        self.assertEqual(report["rejected_records"], [1, 2, 3])
        self.assertEqual(report["valid_subtotal"], "0.00")

    def test_record_limit_rejected(self):
        with self.assertRaises(ValueError):
            analyze_csv(HEADER + "a,甲,1,元\n" * 10001)

    def test_demo_creates_fresh_explicit_formats(self):
        with tempfile.TemporaryDirectory() as folder:
            first = demo(Path(folder))
            second = demo(Path(folder))
            self.assertNotEqual(first["directory"], second["directory"])
            self.assertEqual(first["valid_subtotal"], "25.00")
            self.assertFalse(first["complete"])
            self.assertEqual(first["artifact_formats_created"], ["csv", "json", "html"])
            self.assertEqual(first["office_formats_created"], [])
            self.assertEqual({p.name for p in Path(first["directory"]).iterdir()}, {"input.csv", "quality-report.json", "quality-report.html"})

    def test_cli_reports_errors_without_modifying_input(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.csv"
            path.write_text(DEMO_CSV, encoding="utf-8")
            before = path.read_bytes()
            process = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("csv_quality_lab.py")), "check", "--csv", str(path)], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(process.returncode, 2, process.stderr)
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual({p.name for p in Path(folder).iterdir()}, {"input.csv"})


if __name__ == "__main__":
    unittest.main()
