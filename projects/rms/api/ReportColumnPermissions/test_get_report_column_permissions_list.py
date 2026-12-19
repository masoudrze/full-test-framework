import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Column Permissions")
@allure.story("Get Report Column Permissions List")
@allure.title("Get report column permissions list successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_report_column_permissions_list(ready_user_client):
    with allure.step("Get report column permissions list"):
        response = ready_user_client.get("/RMS/v1/report_column_permissions")
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate report column permission response JSON schema"):
        try:
            assert_json_schema(body, SCHEMAS_DIR / "report_column_permissions" / "get_list.json")
        except ValidationError:
            raise AssertionError("Report column permission response does not match its JSON schema") from None

    with allure.step("Validate report column permissions list"):
        data = body["Data"]
        assert isinstance(data["count"], int) and data["count"] >= 0
        assert isinstance(data["next"], (str, type(None)))
        assert isinstance(data["previous"], (str, type(None)))
        assert isinstance(data["results"], list)
        assert len(data["results"]) <= data["count"]

        for permission in data["results"]:
            assert isinstance(permission["report_column_permission_id"], int)
            assert isinstance(permission["report_id"], int)
            assert isinstance(permission["report_title"], str)
            assert isinstance(permission["user_id"], int)
            assert isinstance(permission["user_full_name"], str)
            assert isinstance(permission["user_name"], str)
            assert isinstance(permission["columns"], list)
            assert all(isinstance(column, str) for column in permission["columns"])
            assert isinstance(permission["created_date"], str)
            assert isinstance(permission["j_create_date"], str)
            assert isinstance(permission["j_modified_date"], str)
