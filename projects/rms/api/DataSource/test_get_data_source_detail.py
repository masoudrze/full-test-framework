import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Get Data Source Detail")
@allure.title("Get Data Source Detail successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_data_source_detail(
    ready_user_client,
    defined_data_source_by_client
):

    with allure.step("Prepare test data"):
        data_source_id = defined_data_source_by_client["data_source_id"]

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/data_source/{data_source_id}"
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate data source detail response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "data_source" / "get_detail.json")
        except ValidationError:
            raise AssertionError("Data source detail response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["data_source_id"], int)
        assert data["data_source_id"] == data_source_id

        for field in [
            "data_source_title",
            "ip",
            "port",
            "user_name",
            "service_name"
        ]:
            assert isinstance(data[field], str)
            assert data[field] == defined_data_source_by_client[field]

        assert isinstance(data["is_active"], bool)
        assert data["is_active"] is True

        assert "password" not in data
