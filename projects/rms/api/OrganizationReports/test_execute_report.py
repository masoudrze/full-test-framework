import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Organization Reports")
@allure.story("Execute Report")
@allure.title("Execute report successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_execute_report(ready_user_with_report_access, defined_report_by_client):
    report_id = defined_report_by_client["report_id"]

    with allure.step("Execute report"):
        payload = {
            "parameters": {"IS_ACTIVE": 1},
            "ordering": "",
            "limit": 10,
            "offset": 0,
        }
        response = ready_user_with_report_access.post(
            f"/RMS/v1/organization_reports/{report_id}/execute", json=payload
        )
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate report execution response JSON schema"):
        try:
            assert_json_schema(body, SCHEMAS_DIR / "organization_reports" / "execute.json")
        except ValidationError:
            raise AssertionError("Report execution response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        data = body["Data"]
        assert isinstance(data["columns"], list)
        assert all(isinstance(column, dict) for column in data["columns"])
        assert isinstance(data["count"], int) and data["count"] >= 0
        assert data["limit"] == payload["limit"]
        assert data["offset"] == payload["offset"]
        assert isinstance(data["results"], list)
        assert len(data["results"]) <= payload["limit"]
        assert all(isinstance(row, dict) for row in data["results"])
