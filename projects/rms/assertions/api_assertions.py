import allure
from requests import Response


def assert_error_response(
    response: Response,
    expected_status_code: int,
    expected_result_code: int,
) -> dict:

    with allure.step("Validate HTTP status code"):
        assert response.status_code == expected_status_code, response.text

    with allure.step("Validate error response"):
        body = response.json()

        assert isinstance(body, dict)
        assert body["Success"] is False
        assert body["EniacResultCode"] == expected_result_code

    return body