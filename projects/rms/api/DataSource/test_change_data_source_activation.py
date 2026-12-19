import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Deactivate Data Source")
@allure.title("Deactivate Data Source successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_deactive_role(ready_user_client,defined_data_source):
    with allure.step("Prepare test data"):
        data_source_id = defined_data_source["data_source_id"]
        is_active = False

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/data_source/{data_source_id}/change_activation",
            json={"is_active" : is_active}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate data source activation response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "common" / "change_activation.json")
        except ValidationError:
            raise AssertionError("Data source activation response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["is_active"] == is_active








@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Activate Data Source")
@allure.title("Activate Data Source successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_active_role(ready_user_client,defined_data_source):
    with allure.step("Prepare test data"):
        data_source_id = defined_data_source["data_source_id"]
        is_active = True

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/data_source/{data_source_id}/change_activation",
            json={"is_active" : is_active}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate data source activation response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "common" / "change_activation.json")
        except ValidationError:
            raise AssertionError("Data source activation response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["is_active"] == is_active
