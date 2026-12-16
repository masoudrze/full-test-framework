import pytest
import allure

from core.config import settings
from core.data_generator import generate_title
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Invalid Data Types")
@allure.title("Invalid data source type - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        pytest.param("data_source_title", [], id="title-array"),
        pytest.param("ip", {}, id="ip-object"),
        pytest.param("port", [], id="port-array"),
        pytest.param("user_name", True, id="username-boolean"),
        pytest.param("password", {}, id="password-object"),
        pytest.param("service_name", [], id="service-name-array"),
    ],
)
def test_define_data_source_invalid_type(
    ready_user_client,
    field,
    invalid_value,
):

    with allure.step("Prepare valid payload"):
        payload = {
            "data_source_title": generate_title("DataSource"),
            "ip": settings.data_source_ip,
            "port": settings.data_source_port,
            "user_name": settings.data_source_username,
            "password": settings.data_source_password,
            "service_name": settings.data_source_service_name,
        }

    with allure.step(f"Set invalid type for {field}"):
        payload[field] = invalid_value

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