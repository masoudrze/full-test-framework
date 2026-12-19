import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Dectivate User")
@allure.title("Dectivate User successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_deactive_user(ready_user_client,created_user_by_client):
    with allure.step("Prepare test data"):
        user_id = created_user_by_client["user_id"]
        is_active = False

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/users/{user_id}/change_activation",
            json={"is_active" : is_active}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate user activation response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "common" / "change_activation.json")
        except ValidationError:
            raise AssertionError("User activation response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["is_active"] == is_active








@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Activate User")
@allure.title("Activate User successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_active_user(ready_user_client,created_user_by_client):
    with allure.step("Prepare test data"):
        user_id = created_user_by_client["user_id"]
        is_active = True

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/users/{user_id}/change_activation",
            json={"is_active" : is_active}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate user activation response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "common" / "change_activation.json")
        except ValidationError:
            raise AssertionError("User activation response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["is_active"] == is_active
