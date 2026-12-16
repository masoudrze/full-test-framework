import pytest
import allure

from core.config import settings
from core.data_generator import generate_title
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Invalid Data Formats")
@allure.title("Invalid data source format - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        pytest.param(
            "ip", "999.999.999.999",
            id="ip-invalid-range",
        ),
        pytest.param(
            "ip", "   ",
            id="ip-whitespace",
        ),
        pytest.param(
            "port", "abc",
            id="port-alphabetic",
        ),
        pytest.param(
            "port", "-1",
            id="port-negative",
        ),
        pytest.param(
            "port", "65536",
            id="port-out-of-range",
        ),
        pytest.param(
            "port", "12.5",
            id="port-decimal",
        ),
        pytest.param(
            "port", "   ",
            id="port-whitespace",
        ),
    ],
)
def test_define_data_source_invalid_format(
    ready_user_client,
    field,
    invalid_value,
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

    with allure.step(f"Set invalid format for {field}"):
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