import pytest

from core.sanitizer import sanitize_data, is_sensitive_field


@pytest.mark.parametrize("field", [
    "password",
    "PASSWORD",
    "confirm_new_password",
    "Authorization",
    "access_token",
    "Access-Token",
    "refresh_token",
    "otp_string",
    "Set-Cookie",
    "X-API-Key",
])
def test_sensitive_fields(field):
    assert is_sensitive_field(field) is True


def test_non_sensitive_fields():
    assert is_sensitive_field("username") is False


def test_nested_data():
    data = {
        "Data": {
            "access_token": "secret",
            "user_id": 10
        }
    }

    result = sanitize_data(data)

    assert result["Data"]["access_token"] == "***"
    assert result["Data"]["user_id"] == 10


def test_list_sanitization():
    data = [
        {"password": "123456"},
        {"otp_string": "456789"}
    ]

    result = sanitize_data(data)

    assert result[0]["password"] == "***"
    assert result[1]["otp_string"] == "***"


def test_original_data_not_modified():
    data = {"password": "123456"}

    sanitize_data(data)

    assert data["password"] == "123456"


def test_confirm_new_password_is_masked():
    data = {
        "body": {
            "confirm_new_password": "example-password"
        }
    }

    result = sanitize_data(data)

    assert result["body"]["confirm_new_password"] == "***"