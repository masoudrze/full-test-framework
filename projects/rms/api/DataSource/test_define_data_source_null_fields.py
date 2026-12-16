import pytest
import allure

from core.config import settings
from core.data_generator import generate_title
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Null Value Validation")
@allure.title("Define data source with null {field}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field",
    [
        "data_source_title",
        "ip",
        "port",
        "user_name",
        "password",
    ],
)
def test_define_data_source_null_field(
    ready_user_client,
    field,
):

    with allure.step("Prepare valid data source payload"):
        payload = {
            "data_source_title": generate_title("DataSource"),
            "ip": settings.data_source_ip,
            "port": settings.data_source_port,
            "user_name": settings.data_source_username,
            "password": settings.data_source_password,
            "service_name": settings.data_source_service_name,
        }

    with allure.step(f"Set {field} to null"):
        payload[field] = None

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/data_source",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )