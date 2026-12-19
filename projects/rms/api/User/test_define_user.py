import pytest
import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from core.data_generator import generate_user_identity
from projects.rms.schemas import SCHEMAS_DIR



@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Define User")
@allure.title("Define User successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_define_user(ready_user_client):

    with allure.step("Prepare test data"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [1]
        }

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 201, response.text

    with allure.step("Validate created user response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "user" / "create.json")
        except ValidationError:
            raise AssertionError("Created user response does not match its JSON schema") from None
