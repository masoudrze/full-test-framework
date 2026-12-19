import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Permissions")
@allure.story("Get User Permissions")
@allure.title("Get user permissions successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_user_permissions(ready_user_client):
    with allure.step("Get user permissions"):
        response = ready_user_client.get("/RMS/v1/permissions/user_permissions")
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "permission" / "get_user_permissions.json")
        except ValidationError:
            raise AssertionError("Response does not match its JSON schema") from None

    with allure.step("Validate user permissions"):
        data = body["Data"]
        assert isinstance(data, list)
        for menu in data:
            assert isinstance(menu["menu_code"], str)
            assert isinstance(menu["menu_english_title"], str)
            assert isinstance(menu["menu_persian_title"], str)
            assert isinstance(menu["parent_menu_code"], (str, type(None)))
            assert isinstance(menu["permissions"], list)
            for permission in menu["permissions"]:
                assert isinstance(permission["permission_id"], int)
                assert isinstance(permission["permission_english_title"], str)
                assert isinstance(permission["permission_persian_title"], str)
                assert isinstance(permission["source"], str)
            assert isinstance(menu["children"], list)
            assert all(isinstance(child, dict) for child in menu["children"])
