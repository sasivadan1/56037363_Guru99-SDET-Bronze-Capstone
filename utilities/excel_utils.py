"""Read exactly one credential record using openpyxl."""
from dataclasses import dataclass, field
from pathlib import Path

from openpyxl import load_workbook


@dataclass(frozen=True)
class Credentials:
    user_id: str = field(repr=False)
    password: str = field(repr=False)


class ExcelUtils:
    @staticmethod
    def read_credentials(file_path: Path, sheet_name: str) -> Credentials:
        if not file_path.is_file():
            raise ValueError(f"Excel test data file not found: {file_path.name}")
        workbook = load_workbook(file_path, read_only=True, data_only=False)
        try:
            if sheet_name not in workbook.sheetnames:
                raise ValueError(f"Excel sheet not found: {sheet_name}")
            sheet = workbook[sheet_name]
            rows = sheet.iter_rows(min_col=1, max_col=2)
            header = next(rows, ())
            if tuple(cell.value for cell in header) != ("User ID", "Password"):
                raise ValueError("Excel headers must be User ID and Password in A1:B1.")
            record = next(rows, ())
            if len(record) != 2 or any(
                cell.data_type == "f" or not isinstance(cell.value, str) or not cell.value.strip()
                for cell in record
            ):
                raise ValueError("Enter one valid demo User ID and Password in cells A2 and B2 as text.")
            if any(any(cell.value is not None for cell in row) for row in rows):
                raise ValueError("Only one credential record is allowed in the Excel file.")
            return Credentials(record[0].value, record[1].value)
        finally:
            workbook.close()
