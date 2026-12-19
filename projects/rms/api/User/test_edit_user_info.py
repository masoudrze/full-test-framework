import pytest
import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from core.data_generator import generate_national_code, generate_mobile
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Edit User")
@allure.title("Edit User successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_edit_user_info(
    ready_user_client,
    created_user_by_client
):

    with allure.step("Prepare test data"):
        user_id = created_user_by_client["user_id"]

        payload = {
            "first_name": "Updated",
            "last_name": "User",
            "national_code": generate_national_code(),
            "mobile": generate_mobile()
        }

        url = f"/RMS/v1/users/{user_id}"

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            url,
            json=payload
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate updated user response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "user" / "update.json")
        except ValidationError:
            raise AssertionError("Updated user response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        for field, expected in payload.items():
            assert isinstance(data[field], str)
            assert data[field] == expected

    # Verify saved changes
    with allure.step("Send GET request"):
        response = ready_user_client.get(url)

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["user_id"] == user_id

        for field, expected in payload.items():
            assert data[field] == expected
