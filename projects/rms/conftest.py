import pytest

from core.api_client import APIClient
from core.config import settings


@pytest.fixture(scope="session")
def api_client():

    client = APIClient(
        base_url=settings.api_base_url,
        timeout=settings.request_timeout,
    )

    client.set_headers({
        "Accept": "application/json; version=v1",
        "Content-Type": "application/json",
        "accept-language": "fa",
    })

    yield client

    client.close()


@pytest.fixture(scope="session")
def authenticated_client(api_client):

    login_response = api_client.post(
        "/RMS/v1/login",
        json={
            "username": settings.username,
            "password": settings.password,
        },
    )

    assert login_response.status_code == 200
    assert login_response.json()["Success"] is True

    otp_response = api_client.post(
        "/RMS/v1/verify_otp",
        json={
            "username": settings.username,
            "otp_string": settings.otp,
        },
    )

    assert otp_response.status_code == 200
    assert otp_response.json()["Success"] is True

    access_token = otp_response.json()["Data"]["access_token"]

    assert access_token

    api_client.set_headers({
        "Authorization": f"Bearer {access_token}"
    })

    return api_client