"""Offline tests for configuration and Excel reader, independent of Selenium."""
import tempfile
import unittest
from pathlib import Path

from openpyxl import Workbook, load_workbook

from config.settings import ROOT, Settings
from utilities.excel_utils import ExcelUtils


class SettingsTests(unittest.TestCase):
    def test_default_config(self):
        settings = Settings.load()
        self.assertTrue(settings.browsers)
        self.assertTrue(set(settings.browsers) <= {"chrome", "edge"})
        self.assertEqual(settings.data_file, ROOT / "testdata" / "TestData.xlsx")

    def test_single_browser_and_invalid_browser(self):
        original = (ROOT / ".env").read_text(encoding="utf-8")
        import re
        original = re.sub(r"^BROWSER=.*$", "BROWSER=chrome,edge", original, flags=re.MULTILINE)
        with tempfile.TemporaryDirectory() as folder:
            env = Path(folder) / ".env"
            for browser in ("chrome", "edge"):
                env.write_text(original.replace("BROWSER=chrome,edge", f"BROWSER={browser}"), encoding="utf-8")
                self.assertEqual(Settings.load(env).browsers, (browser,))
            env.write_text(original.replace("BROWSER=chrome,edge", "BROWSER=unknown"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "BROWSER"):
                Settings.load(env)


class ExcelTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "TestData.xlsx"

    def write(self, rows):
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Sheet1"
        for row in rows:
            sheet.append(row)
        workbook.save(self.path)
        workbook.close()

    def test_valid_single_record(self):
        self.write([["User ID", "Password"], ["offline_test_id", "offline_test_password"]])
        record = ExcelUtils.read_credentials(self.path, "Sheet1")
        self.assertEqual(record.user_id, "offline_test_id")
        self.assertEqual(record.password, "offline_test_password")
        self.assertNotIn("offline_test_password", repr(record))

    def test_blank_record_rejected(self):
        self.write([["User ID", "Password"]])
        with self.assertRaisesRegex(ValueError, "A2 and B2"):
            ExcelUtils.read_credentials(self.path, "Sheet1")

    def test_multiple_records_rejected(self):
        self.write([["User ID", "Password"], ["a", "b"], ["c", "d"]])
        with self.assertRaisesRegex(ValueError, "Only one"):
            ExcelUtils.read_credentials(self.path, "Sheet1")

    def test_wrong_headers_rejected(self):
        self.write([["Username", "Password"], ["a", "b"]])
        with self.assertRaisesRegex(ValueError, "headers"):
            ExcelUtils.read_credentials(self.path, "Sheet1")

    def test_missing_sheet_rejected(self):
        self.write([["User ID", "Password"], ["a", "b"]])
        with self.assertRaisesRegex(ValueError, "sheet not found"):
            ExcelUtils.read_credentials(self.path, "Other")

    def test_formula_rejected(self):
        self.write([["User ID", "Password"], ["a", "=1+1"]])
        with self.assertRaisesRegex(ValueError, "A2 and B2"):
            ExcelUtils.read_credentials(self.path, "Sheet1")

    def test_bundled_template_headers(self):
        workbook = load_workbook(ROOT / "testdata" / "TestData.xlsx", read_only=True)
        try:
            sheet = workbook["Sheet1"]
            self.assertEqual((sheet["A1"].value, sheet["B1"].value), ("User ID", "Password"))
        finally:
            workbook.close()


if __name__ == "__main__":
    unittest.main()
