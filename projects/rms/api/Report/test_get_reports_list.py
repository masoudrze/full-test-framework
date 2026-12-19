import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Report')
@allure.story('Get Reports List')
@allure.title('Get reports list successfully')
@allure.severity(allure.severity_level.NORMAL)
def test_get_reports_list(ready_user_client):

    response = ready_user_client.get("/RMS/v1/reports")

    assert response.status_code == 200, response.text

    with allure.step("Validate report list response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report" / "get_list.json")
        except ValidationError:
            raise AssertionError("Report list response does not match its JSON schema") from None

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert isinstance(data["count"], int)
    assert isinstance(data["results"], list)
    assert "next" in data
    assert "previous" in data

    for report in data["results"]:
        assert isinstance(report["report_id"], int)
        assert isinstance(report["report_title"], str)
        assert isinstance(report["report_category"], int)
        assert isinstance(report["report_category_title"], str)
        assert isinstance(report["is_active"], bool)
        assert isinstance(report["created_date"], str)
        assert isinstance(report["j_create_date"], str)


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Report')
@allure.story('Get Report List')
@allure.title('Defined report exists in list')
@allure.severity(allure.severity_level.NORMAL)
def test_defined_report_exists_in_list(
    ready_user_client, defined_report_by_client
):

    report_id = defined_report_by_client["report_id"]

    response = ready_user_client.get("/RMS/v1/reports")

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    reports = body["Data"]["results"]

    assert any(
        report["report_id"] == report_id
        and report["report_title"] == defined_report_by_client["report_title"]
        for report in reports
    ), f"Report {report_id} not found in reports list"
