import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Get Role Detail")
@allure.title("Get Role detail successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_role_detail(
    ready_user_client,
    role_with_permissions_by_client
):

    with allure.step("Prepare test data"):
        role_id = role_with_permissions_by_client["role_id"]

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/roles/{role_id}"
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate role detail response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "role" / "get_detail.json")
        except ValidationError:
            raise AssertionError("Role detail response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["role_id"], int)
        assert data["role_id"] == role_id

        assert isinstance(data["title"], str)
        assert data["title"] == role_with_permissions_by_client["title"]

        assert isinstance(data["is_active"], bool)
        assert data["is_active"] == role_with_permissions_by_client["is_active"]

        assert isinstance(data["j_create_date"], str)
        assert isinstance(data["created_by"], int)

        assert isinstance(data["modified_by"], (int, type(None)))
        assert isinstance(data["j_modified_date"], (str, type(None)))

        assert isinstance(data["created_user_ip"], str)
        assert isinstance(data["permissions"], list)

        for permission in data["permissions"]:
            assert isinstance(permission, str)
