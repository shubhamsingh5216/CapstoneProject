
from pathlib import Path
from openpyxl import load_workbook


class ExcelReader:

    @staticmethod
    def get_login_credentials():

        project_root = Path(__file__).resolve().parent.parent

        excel_path = project_root / "test_data" / "TestData.xlsx"

        workbook = load_workbook(excel_path)

        try:
            sheet = workbook.active

            user_id = sheet["A2"].value
            password = sheet["B2"].value

            if not user_id or not password:
                raise ValueError("User ID or Password is missing in Excel.")

            return user_id, password

        finally:
            workbook.close()
