import pytest

from core.api_client import APIClient
from core.config import settings


@pytest.mark.api
@pytest.mark.smoke
def test_login_with_valid_credentials():

    client = APIClient(
        base_url=settings.api_base_url,
        timeout=settings.request_timeout,
    )

    try:
        response = client.post(
            "/RMS/v1/login",
            json={
                "username": settings.username,
                "password": settings.password,
            },
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
                "accept-language": "fa",
            },
        )

        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")

        assert response.status_code == 200

    finally:
        client.close()

# python -m pytest projects/rms/api/test_login.py -v -s