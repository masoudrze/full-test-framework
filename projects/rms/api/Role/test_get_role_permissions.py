import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Get Role Permissions")
@allure.title("Get Role permissions successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_role_permissions(
    ready_user_client,
    role_with_permissions_by_client
):

    with allure.step("Prepare test data"):
        role_id = role_with_permissions_by_client["role_id"]

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/roles/{role_id}/access"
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

        assert isinstance(data["role_id"], int)
        assert data["role_id"] == role_id

        permissions = data["permissions"]
        permission_ids = data["permission_ids"]

        assert isinstance(permissions, list)
        assert isinstance(permission_ids, list)

        assert len(permissions) > 0

        for permission in permissions:

            assert isinstance(permission["permission_id"], int)
            assert permission["permission_id"] > 0

            assert isinstance(permission["permission_english_title"], str)
            assert isinstance(permission["permission_persian_title"], str)

            assert isinstance(permission["menu_english_title"], str)
            assert isinstance(permission["menu_persian_title"], str)

            assert isinstance(permission["menu_code"], str)
            assert isinstance(permission["parent_menu_code"], (str, type(None)))

        for permission_id in permission_ids:
            assert isinstance(permission_id, int)

        assert len(permission_ids) == len(set(permission_ids))


        # assert set(permission_ids) == {
        #     permission["permission_id"]
        #     for permission in permissions
        # }

        # assert set(permission_ids) == set(range(5, 47))

        available_permission_ids = {
            permission["permission_id"]
            for permission in permissions
        }

        assert set(permission_ids).issubset(available_permission_ids)

        assert set(permission_ids) == set(range(5, 47))
