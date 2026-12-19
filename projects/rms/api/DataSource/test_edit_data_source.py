import pytest
import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from core.data_generator import generate_title
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Edit Data Source")
@allure.title("Edit Data Source successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_edit_data_source(ready_user_client,defined_data_source):
    with allure.step("Prepare test data"):
        data_source_id = defined_data_source["data_source_id"]
        data_source_title = generate_title("Edited-Data-source")
        ip = "192.168.2.2"
        port = "4321"
        user_name = "user2"
        password = "password2"
        service_name = "service_name2"


    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/data_source/{data_source_id}",
            json={
                    "data_source_title": data_source_title,
                    "ip": ip,
                    "port": port,
                    "user_name": user_name,
                    "password": password,
                    "service_name": service_name
            },

        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate updated data source response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "data_source" / "update.json")
        except ValidationError:
            raise AssertionError("Updated data source response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["data_source_id"], int)
        assert data["data_source_id"] > 0
        assert data["data_source_title"] == data_source_title
        assert data["ip"] == ip
        assert data["port"] == port
        assert data["user_name"] == user_name
        assert data["service_name"] == service_name
        assert data["is_active"] is True
