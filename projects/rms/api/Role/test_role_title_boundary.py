import pytest
import allure
import secrets
import string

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

            assert body["Success"] is True
            assert body["EniacResultCode"] == 0
            assert body["Data"]["title"] == title