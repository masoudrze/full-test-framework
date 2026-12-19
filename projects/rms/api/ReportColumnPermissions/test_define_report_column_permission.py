import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Column Permissions")
@allure.story("Define Report Column Permission")
@allure.title("Define report column permission successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_define_report_column_permission(
    ready_user_client, defined_user, defined_report_by_client
):
    payload = {
        "report_id": defined_report_by_client["report_id"],
        "user_id": defined_user["user_id"],
        "columns": ["MODIFIED_DATE", "CREATED_USER_IP", "CREATED_BY"],
    }

    with allure.step("Define report column permission"):
        response = ready_user_client.post(
            "/RMS/v1/report_column_permissions", json=payload
        )
        assert response.status_code == 201, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate report column permission response JSON schema"):
        try:
            assert_json_schema(body, SCHEMAS_DIR / "report_column_permissions" / "create.json")
        except ValidationError:
            raise AssertionError("Report column permission response does not match its JSON schema") from None

    with allure.step("Validate created permission"):
        data = body["Data"]
        assert isinstance(data["report_column_permission_id"], int)
        assert data["report_column_permission_id"] > 0
        assert data["report_id"] == payload["report_id"]
        assert data["user_id"] == payload["user_id"]
        assert data["columns"] == payload["columns"]
        assert data["report_title"] == defined_report_by_client["report_title"]
        assert data["user_name"] == defined_user["user_name"]
