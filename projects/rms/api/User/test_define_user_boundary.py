import pytest
import allure

from core.data_generator import (
    generate_user_identity,
    generate_string,
    generate_password,
    generate_mobile,
    generate_national_code,
)

from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Define User Boundary Testing")
@allure.title("User boundary validation - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, value_factory",
    [
        pytest.param(
            "first_name",
            lambda: generate_string(101),
            id="first-name-max-plus-1",
        ),
        pytest.param(
            "last_name",
            lambda: generate_string(101),
            id="last-name-max-plus-1",
        ),
        pytest.param(
            "user_name",
            lambda: "",
            id="username-min-minus-1",
        ),
        pytest.param(
            "user_name",
            lambda: generate_string(51),
            id="username-max-plus-1",
        ),
        pytest.param(
            "password",
            lambda: generate_password(7),
            id="password-min-minus-1",
        ),
        pytest.param(
            "password",
            lambda: generate_password(51),
            id="password-max-plus-1",
        ),
        pytest.param(
            "mobile",
            lambda: generate_mobile()[:-1],
            id="mobile-min-minus-1",
        ),
        pytest.param(
            "mobile",
            lambda: generate_mobile() + "1",
            id="mobile-max-plus-1",
        ),
        pytest.param(
            "national_code",
            lambda: generate_national_code() + "1",
            id="national-code-max-plus-1",
        ),
    ],
)
def test_define_user_boundary_negative(
    ready_user_client,
    field,
    value_factory,
):

    with allure.step("Prepare valid user data"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [1],
        }

    with allure.step(f"Set invalid boundary value for {field}"):
        payload[field] = value_factory()

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )






@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Define User Boundary Testing")
@allure.title("Valid user boundary - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, value_factory",
    [
        pytest.param(
            "first_name",
            lambda: generate_string(100),
            id="first-name-max",
        ),
        pytest.param(
            "last_name",
            lambda: generate_string(100),
            id="last-name-max",
        ),
        pytest.param(
            "user_name",
            lambda: generate_string(1),
            id="username-min",
        ),
        pytest.param(
            "user_name",
            lambda: generate_string(50),
            id="username-max",
        ),
        pytest.param(
            "password",
            lambda: generate_password(8),
            id="password-min",
        ),
        pytest.param(
            "password",
            lambda: generate_password(50),
            id="password-max",
        ),
        pytest.param(
            "mobile",
            generate_mobile,
            id="mobile-exact-length",
        ),
        pytest.param(
            "national_code",
            generate_national_code,
            id="national-code-max",
        ),
        pytest.param(
            "national_code",
            lambda: None,
            id="national-code-null",
        ),
    ],
)
def test_define_user_boundary_positive(
    ready_user_client,
    field,
    value_factory,
):

    with allure.step("Prepare valid user data"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [1],
        }

    with allure.step(f"Set valid boundary value for {field}"):
        payload[field] = value_factory()

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    with allure.step("Validate successful response"):
        assert response.status_code == 201, response.text

        body = response.json()

        with allure.step("Validate created response JSON schema"):
            try:
                assert_json_schema(body, SCHEMAS_DIR / "user" / "create.json")
            except ValidationError:
                raise AssertionError("Created response does not match its JSON schema") from None

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert body["Data"]["user_id"] > 0
        assert "password" not in body["Data"]