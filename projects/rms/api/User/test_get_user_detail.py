import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Get User Detail")
@allure.title("Get User detail successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_user_detail(
    ready_user_client,
    created_user_by_client
):

    with allure.step("Prepare test data"):
        user_id = created_user_by_client["user_id"]

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/users/{user_id}"
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate user detail response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "user" / "get_detail.json")
        except ValidationError:
            raise AssertionError("User detail response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["user_id"], int)
        assert data["user_id"] == user_id

        for field in [
            "first_name",
            "last_name",
            "national_code",
            "mobile",
            "user_name"
        ]:
            assert isinstance(data[field], str)
            assert data[field] == created_user_by_client[field]

        assert isinstance(data["is_active"], bool)
        assert data["is_active"] is True

        assert isinstance(data["j_create_date"], str)
        assert isinstance(data["created_date"], str)
        assert isinstance(data["created_by"], int)

        assert isinstance(data["modified_by"], (int, type(None)))
        assert isinstance(data["j_modified_date"], (str, type(None)))

        assert isinstance(data["created_user_ip"], str)

        for field in [
            "roles",
            "permissions",
            "report_categories",
            "reports"
        ]:
            assert isinstance(data[field], list)

            for item in data[field]:
                assert isinstance(item, str)
