import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Define Role Permissions")
@allure.title("Define Role permissions successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_define_role_permissions(ready_user_client, defined_role):

    with allure.step("Prepare test data"):
        role_id = defined_role["role_id"]
        permission_ids = [5, 6]

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/roles/{role_id}/access",
            json={"permission_ids": permission_ids}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate role access response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "role" / "access.json")
        except ValidationError:
            raise AssertionError("Role access response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["role_id"] == role_id
        assert set(data["permission_ids"]) == set(permission_ids)
