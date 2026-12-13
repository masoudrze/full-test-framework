import json

from unittest.mock import Mock, patch

from core.allure_reporter import (
    attach_request,
    attach_response,
    attach_error,
    MAX_ATTACHMENT_SIZE,
)


@patch("core.allure_reporter.allure.attach")
def test_attach_request(mock_attach):
    attach_request(
        method="POST",
        url="https://example.com/login",
        body={"password": "123456"}
    )

    mock_attach.assert_called_once()

    data = json.loads(mock_attach.call_args.kwargs["body"])

    assert data["method"] == "POST"
    assert data["body"]["password"] == "***"


@patch("core.allure_reporter.allure.attach")
def test_attach_response(mock_attach):
    response = Mock()
    response.status_code = 200
    response.headers = {}
    response.json.return_value = {
        "access_token": "secret"
    }

    attach_response(response, 125.5)

    data = json.loads(mock_attach.call_args.kwargs["body"])

    assert data["status_code"] == 200
    assert data["response_time_ms"] == 125.5
    assert data["body"]["access_token"] == "***"


@patch("core.allure_reporter.allure.attach")
def test_large_attachment(mock_attach):
    attach_request(
        method="POST",
        url="https://example.com",
        body={"data": "A" * (MAX_ATTACHMENT_SIZE + 1)}
    )

    data = json.loads(mock_attach.call_args.kwargs["body"])

    assert data["message"] == "Attachment exceeded size limit"


@patch("core.allure_reporter.allure.attach")
def test_attach_error(mock_attach):
    attach_error(TimeoutError())

    mock_attach.assert_called_once()

    assert mock_attach.call_args.kwargs["body"] == "TimeoutError"