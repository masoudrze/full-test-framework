from io import BytesIO
import csv
from io import StringIO
from zipfile import ZipFile, is_zipfile

import allure
import pytest


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Organization Reports")
@allure.story("Export Report XLSX")
@allure.title("Export report as XLSX successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_export_report_xlsx(ready_user_with_report_access, defined_report_by_client):
    report_id = defined_report_by_client["report_id"]
    media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    with allure.step("Export report as XLSX"):
        payload = {
            "parameters": {"IS_ACTIVE": 1},
            "ordering": "",
            "limit": 10,
            "offset": 0,
            "file_type": "xlsx",
        }
        response = ready_user_with_report_access.post(
            f"/RMS/v1/organization_reports/{report_id}/export",
            json=payload,
        )
        assert response.status_code == 200, response.text
        assert response.headers["Content-Type"].split(";")[0].strip().lower() == media_type

    with allure.step("Validate XLSX file"):
        workbook = BytesIO(response.content)
        assert is_zipfile(workbook)
        with ZipFile(workbook) as archive:
            assert "[Content_Types].xml" in archive.namelist()
            assert "xl/workbook.xml" in archive.namelist()





@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Organization Reports")
@allure.story("Export Report CSV")
@allure.title("Export report as CSV successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_export_report_csv(ready_user_with_report_access, defined_report_by_client):
    report_id = defined_report_by_client["report_id"]
    media_type = "application/octet-stream"

    with allure.step("Export report as CSV"):
        payload = {
            "parameters": {"IS_ACTIVE": 1},
            "ordering": "",
            "limit": 10,
            "offset": 0,
            "file_type": "csv",
        }
        response = ready_user_with_report_access.post(
            f"/RMS/v1/organization_reports/{report_id}/export",
            json=payload,
        )
        assert response.status_code == 200, response.text
        assert response.headers["Content-Type"].split(";")[0].strip().lower() == media_type

    with allure.step("Validate CSV file"):
        content = response.content.decode("utf-8-sig")
        rows = list(csv.reader(StringIO(content)))
        assert rows
        assert any(field.strip() for field in rows[0])





@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Organization Reports")
@allure.story("Export Report TXT")
@allure.title("Export report as TXT successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_export_report_txt(ready_user_with_report_access, defined_report_by_client):
    report_id = defined_report_by_client["report_id"]
    media_type = "application/octet-stream"

    with allure.step("Export report as TXT"):
        payload = {
            "parameters": {"IS_ACTIVE": 1},
            "ordering": "",
            "limit": 10,
            "offset": 0,
            "file_type": "txt",
        }
        response = ready_user_with_report_access.post(
            f"/RMS/v1/organization_reports/{report_id}/export",
            json=payload,
        )
        assert response.status_code == 200, response.text
        assert response.headers["Content-Type"].split(";")[0].strip().lower() == media_type

    with allure.step("Validate TXT file"):
        content = response.content.decode("utf-8-sig")
        assert content.strip()
