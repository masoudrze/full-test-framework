import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Get User Permissions")
@allure.title("Get User Permissions successfully")
@allure.severity(allure.severity_level.NORMAL)

@pytest.mark.api
def test_get_user_permissions(
    ready_user_client,
    created_user_by_client
):

    with allure.step("Prepare test data"):
        user_id = created_user_by_client["user_id"]

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/users/{user_id}/access"
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate user access response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "user" / "access.json")
        except ValidationError:
            raise AssertionError("User access response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["user_id"], int)
        assert data["user_id"] == user_id

        # roles = data["roles"]
        role_ids = data["role_ids"]

        permissions = data["permissions"]
        permission_ids = data["permission_ids"]

        report_categories = data["report_categories"]
        report_category_ids = data["report_category_ids"]

        report_ids = data["report_ids"]

        # Validate list types
        for field in [
            # "roles",
            "role_ids",
            "permissions",
            "permission_ids",
            "report_categories",
            "report_category_ids",
            "report_ids"
        ]:
            assert isinstance(data[field], list)

        # Validate roles
        assert set(role_ids) == {1}

        # Validate permissions
        for permission in permissions:

            assert isinstance(permission["permission_id"], int)
            assert permission["permission_id"] > 0

            assert isinstance(permission["permission_english_title"], str)
            assert isinstance(permission["permission_persian_title"], str)

            assert isinstance(permission["menu_english_title"], str)
            assert isinstance(permission["menu_persian_title"], str)

            assert isinstance(permission["menu_code"], str)
            assert isinstance(permission["parent_menu_code"], (str, type(None)))

        assert set(permission_ids).issubset({
            permission["permission_id"]
            for permission in permissions
        })

#######

        expected_permissions = set(range(5, 47))

        # Temporary admin permission
        if set(role_ids) == {1}:
            assert set(permission_ids) - {61} == expected_permissions
        else:
            assert set(permission_ids) == expected_permissions

#######
        # Validate report categories
        for category in report_categories:

            assert isinstance(category["report_category_id"], int)
            assert category["report_category_id"] > 0

            assert isinstance(category["report_category_title"], str)
            assert isinstance(category["parent_category_id"], (int, type(None)))

            assert isinstance(category["reports"], list)
            assert isinstance(category["children"], list)

            for report in category["reports"]:

                assert isinstance(report["report_id"], int)
                assert report["report_id"] > 0
                assert isinstance(report["report_title"], str)
                assert isinstance(report["report_category_id"], int)

                assert report["report_category_id"] == category["report_category_id"]

        # Validate assigned IDs
        for ids in [
            role_ids,
            permission_ids,
            report_category_ids,
            report_ids
        ]:

            for item_id in ids:
                assert isinstance(item_id, int)
                assert item_id > 0

            assert len(ids) == len(set(ids))
