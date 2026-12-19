import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Deactivate Report")
@allure.title("Deactivate report successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_deactive_report(ready_user_client, defined_report_by_client):
    with allure.step("Prepare test data"):
        report_id = defined_report_by_client["report_id"]
        is_active = False

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/reports/{report_id}/change_activation",
            json={"is_active": is_active},
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate report activation response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "common" / "change_activation.json")
        except ValidationError:
            raise AssertionError("Report activation response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert body["Data"]["is_active"] is is_active


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Activate Report")
@allure.title("Activate report successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_active_report(ready_user_client, defined_report_by_client):
    with allure.step("Prepare inactive report"):
        report_id = defined_report_by_client["report_id"]
        endpoint = f"/RMS/v1/reports/{report_id}/change_activation"
        response = ready_user_client.patch(endpoint, json={"is_active": False})
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert body["Data"]["is_active"] is False

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(endpoint, json={"is_active": True})

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate report activation response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "common" / "change_activation.json")
        except ValidationError:
            raise AssertionError("Report activation response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert body["Data"]["is_active"] is True
