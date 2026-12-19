import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Get Role List")
@allure.title("Get Role list successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_roles(ready_user_client):

    with allure.step("Send GET request"):
        response = ready_user_client.get("/RMS/v1/roles")

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate role list response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "role" / "get_list.json")
        except ValidationError:
            raise AssertionError("Role list response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["count"], int)
        assert data["count"] >= 0

        assert "next" in data
        assert "previous" in data

        roles = data["results"]

        assert isinstance(roles, list)
        assert len(roles) <= data["count"]

        for role in roles:

            assert isinstance(role["role_id"], int)
            assert role["role_id"] > 0
            assert isinstance(role["title"], str)
            assert isinstance(role["is_active"], bool)
            assert isinstance(role["j_create_date"], str)

        role_ids = [role["role_id"] for role in roles]

        assert len(role_ids) == len(set(role_ids))


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Role')
@allure.story('Created Role Exists In List')
@allure.title('Created role exists in list successfully')
@allure.severity(allure.severity_level.NORMAL)
def test_created_role_exists_in_list(
    ready_user_client,
    role_with_permissions_by_client
):

    with allure.step("Prepare test data"):
        url = "/RMS/v1/roles"
        found_role = None

    with allure.step("Search paginated API results"):
        while url:

            response = ready_user_client.get(url)

            assert response.status_code == 200, response.text

            data = response.json()["Data"]

            print("Expected ID:", role_with_permissions_by_client["role_id"])
            print("Count:", data["count"])
            print("Role IDs:", [r["role_id"] for r in data["results"]])

            found_role = next(
                (
                    role for role in data["results"]
                    if role["role_id"] == role_with_permissions_by_client["role_id"]
                ),
                None
            )

            if found_role is not None:
                break

            url = data["next"]

    with allure.step("Validate response data"):
        assert found_role is not None, "Created role not found"

        for field in [
            "title",
            "is_active"
        ]:
            assert found_role[field] == role_with_permissions_by_client[field], field
