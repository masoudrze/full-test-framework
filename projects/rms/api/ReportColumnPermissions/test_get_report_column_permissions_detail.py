import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Column Permissions")
@allure.story("Get Report Column Permission Detail")
@allure.title("Get report column permission detail successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_report_column_permissions_detail(
    ready_user_client, defined_report_column_permission_by_client
):
    permission = defined_report_column_permission_by_client
    permission_id = permission["report_column_permission_id"]

    with allure.step("Get report column permission detail"):
        response = ready_user_client.get(
            f"/RMS/v1/report_column_permissions/{permission_id}"
        )
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate report column permission response JSON schema"):
        try:
            assert_json_schema(body, SCHEMAS_DIR / "report_column_permissions" / "get_detail.json")
        except ValidationError:
            raise AssertionError("Report column permission response does not match its JSON schema") from None

    with allure.step("Validate report column permission detail"):
        data = body["Data"]
        assert data["report_column_permission_id"] == permission_id
        assert data["report_id"] == permission["report_id"]
        assert data["report_title"] == permission["report_title"]
        assert data["user_id"] == permission["user_id"]
        assert data["user_name"] == permission["user_name"]
        assert data["columns"] == permission["columns"]
        assert isinstance(data["user_full_name"], str)
        assert isinstance(data["created_date"], str)
        assert isinstance(data["j_create_date"], str)
        assert isinstance(data["query"], str)
        assert isinstance(data["created_by"], int)
        assert isinstance(data["created_by_name"], str)
        assert isinstance(data["created_user_ip"], str)
        assert isinstance(data["j_modified_date"], (str, type(None)))
        assert isinstance(data["modified_by"], (int, type(None)))
        assert isinstance(data["modified_by_name"], (str, type(None)))
        assert isinstance(data["modified_date"], (str, type(None)))
