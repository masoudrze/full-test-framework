import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Column Permissions")
@allure.story("Edit Report Column Permission")
@allure.title("Edit report column permission successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_edit_report_column_permissions(
    ready_user_client, defined_report_column_permission_by_client
):
    permission = defined_report_column_permission_by_client
    permission_id = permission["report_column_permission_id"]
    payload = {
        "report_id": permission["report_id"],
        "user_id": permission["user_id"],
        "columns": ["USER_ID", "FIRST_NAME", "LAST_NAME"],
    }

    with allure.step("Edit report column permission"):
        response = ready_user_client.patch(
            f"/RMS/v1/report_column_permissions/{permission_id}", json=payload
        )
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate report column permission response JSON schema"):
        try:
            assert_json_schema(body, SCHEMAS_DIR / "report_column_permissions" / "update.json")
        except ValidationError:
            raise AssertionError("Report column permission response does not match its JSON schema") from None

    with allure.step("Validate updated permission"):
        data = body["Data"]
        assert data["report_column_permission_id"] == permission_id
        assert data["report_id"] == payload["report_id"]
        assert data["user_id"] == payload["user_id"]
        assert data["columns"] == payload["columns"]
        assert data["report_title"] == permission["report_title"]
        assert data["user_name"] == permission["user_name"]
