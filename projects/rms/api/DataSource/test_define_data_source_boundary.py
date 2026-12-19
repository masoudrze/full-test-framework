import pytest
import allure

from core.config import settings
from core.data_generator import generate_string, generate_title
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.boundary_test_data import unused_single_character_title
from projects.rms.schemas import SCHEMAS_DIR
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Data Source Boundary Testing")
@allure.title("Data source boundary - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, value_factory, expected_status",
    [
        pytest.param(
            "data_source_title",
            lambda: "",
            400,
            id="title-min-minus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "data_source_title",
            lambda: generate_string(1),
            201,
            id="title-min",
        ),
        pytest.param(
            "data_source_title",
            lambda: generate_string(2),
            201,
            id="title-min-plus-1",
        ),
        pytest.param(
            "data_source_title",
            lambda: generate_string(49),
            201,
            id="title-max-minus-1",
        ),
        pytest.param(
            "data_source_title",
            lambda: generate_string(50),
            201,
            id="title-max",
        ),
        pytest.param(
            "data_source_title",
            lambda: generate_string(51),
            400,
            id="title-max-plus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "ip",
            lambda: "",
            400,
            id="ip-empty",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "port",
            lambda: "",
            400,
            id="port-empty",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "port",
            lambda: "123456",
            400,
            id="port-max-plus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "user_name",
            lambda: "",
            400,
            id="username-empty",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "user_name",
            lambda: generate_string(51),
            400,
            id="username-max-plus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "password",
            lambda: "",
            400,
            id="password-empty",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "password",
            lambda: generate_string(256),
            400,
            id="password-max-plus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "service_name",
            lambda: generate_string(51),
            400,
            id="service-name-max-plus-1",
            marks=pytest.mark.negative,
        ),
    ],
)
def test_define_data_source_boundary(
    ready_user_client,
    field,
    value_factory,
    expected_status,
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

    with allure.step(f"Set boundary value for {field}"):
        value = value_factory()
        if field == "data_source_title" and expected_status == 201 and len(value) == 1:
            value = unused_single_character_title(ready_user_client, "/RMS/v1/data_source", field)
        payload[field] = value

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/data_source",
            json=payload,
        )

    if expected_status == 400:
        assert_error_response(
            response=response,
            expected_status_code=400,
            expected_result_code=400,
        )

    else:
        with allure.step("Validate successful response"):
            assert response.status_code == 201, response.text

            body = response.json()

            with allure.step("Validate created response JSON schema"):
                try:
                    assert_json_schema(body, SCHEMAS_DIR / "data_source" / "create.json")
                except ValidationError:
                    raise AssertionError("Created response does not match its JSON schema") from None

            assert body["Success"] is True
            assert body["EniacResultCode"] == 0

            data = body["Data"]

            assert data["data_source_id"] > 0
            assert data["data_source_title"] == payload["data_source_title"]
            assert "password" not in data
