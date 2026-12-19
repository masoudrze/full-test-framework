import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Audit Log")
@allure.story("Get Audit Log List")
@allure.title("Get audit log list successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_audit_log_list(ready_user_client):
    with allure.step("Get audit log list"):
        response = ready_user_client.get("/RMS/v1/audit_log")
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "audit_log" / "get_list.json")
        except ValidationError:
            raise AssertionError("Response does not match its JSON schema") from None

    with allure.step("Validate audit log list"):
        data = body["Data"]
        assert isinstance(data["count"], int) and data["count"] >= 0
        assert isinstance(data["next"], (str, type(None)))
        assert isinstance(data["previous"], (str, type(None)))
        assert isinstance(data["results"], list)
        assert len(data["results"]) <= data["count"]

        for log in data["results"]:
            assert isinstance(log["audit_log_id"], int)
            assert isinstance(log["role_name"], str)
            assert isinstance(log["user_full_name"], str)
            assert isinstance(log["description"], str)
            assert isinstance(log["service_name"], str)
            assert isinstance(log["action_type_name"], str)
            assert isinstance(log["action_type"], int)
            assert isinstance(log["j_create_date"], str)
