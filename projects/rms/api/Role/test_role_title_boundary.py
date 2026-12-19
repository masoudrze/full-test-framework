import pytest
import allure
import secrets
import string

from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.boundary_test_data import unused_single_character_title
from projects.rms.schemas import SCHEMAS_DIR
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Role Title Boundary Testing")
@allure.title("Role title length - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "length, expected_status",
    [
        pytest.param(0, 400, id="min-minus-1", marks=pytest.mark.negative),
        pytest.param(1, 201, id="min"),
        pytest.param(2, 201, id="min-plus-1"),
        pytest.param(99, 201, id="max-minus-1"),
        pytest.param(100, 201, id="max"),
        pytest.param(101, 400, id="max-plus-1", marks=pytest.mark.negative),
    ],
)
def test_role_title_boundary(
    ready_user_client,
    length,
    expected_status,
):

    with allure.step(f"Generate title with {length} characters"):
        title = "".join(
            secrets.choice(string.ascii_letters)
            for _ in range(length)
        )
        if length == 1 and expected_status == 201:
            title = unused_single_character_title(ready_user_client, "/RMS/v1/roles", "title")

        assert len(title) == length

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/roles",
            json={"title": title},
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
                    assert_json_schema(body, SCHEMAS_DIR / "role" / "create.json")
                except ValidationError:
                    raise AssertionError("Created response does not match its JSON schema") from None

            assert body["Success"] is True
            assert body["EniacResultCode"] == 0
            assert body["Data"]["title"] == title
