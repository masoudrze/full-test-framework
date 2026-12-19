import pytest
import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from core.data_generator import generate_title
from projects.rms.schemas import SCHEMAS_DIR

@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Define Role")
@allure.title("Define Role successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_define_role(ready_user_client):

    with allure.step("Prepare test data"):
        title = generate_title("Role")

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/roles",
            json={"title": title},
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 201, response.text

    with allure.step("Validate created role response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "role" / "create.json")
        except ValidationError:
            raise AssertionError("Created role response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["role_id"], int)
        assert data["role_id"] > 0
        assert data["title"] == title
        assert data["is_active"] is True
