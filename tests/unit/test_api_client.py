from unittest.mock import patch

import requests

from core.api_client import APIClient
from core.exceptions import APITimeoutError


def test_get_request():
    client = APIClient(base_url="https://example.com")

    with patch.object(client.session, "request") as mock_request:
        client.get("/users", params={"page": 1})

    mock_request.assert_called_once_with(
        "GET",
        "https://example.com/users",
        params={"page": 1},
        timeout=30,
    )

    client.close()


def test_set_token():
    client = APIClient(base_url="https://example.com")

    client.set_token("test-token")

    assert client.session.headers["Authorization"] == "Bearer test-token"

    client.close()


def test_request_timeout():
    client = APIClient(base_url="https://example.com")

    with patch.object(
        client.session,
        "request",
        side_effect=requests.exceptions.Timeout,
    ):
        try:
            client.get("/users")
            assert False, "APITimeoutError was not raised"
        except APITimeoutError:
            pass

    client.close()


def test_close():
    client = APIClient(base_url="https://example.com")

    with patch.object(client.session, "close") as mock_close:
        client.close()

    mock_close.assert_called_once()