import pytest
from core.api_client import APIClient
from core.config import settings


def create_api_client():
    client = APIClient(
        base_url=settings.api_base_url,
        timeout=settings.request_timeout,
    )

    client.set_headers({
        "Accept": "application/json; version=v1",
        "Content-Type": "application/json",
        "accept-language": "fa",
    })

    return client


@pytest.fixture
def unauthenticated_client():
    client = create_api_client()
    try:
        yield client
    finally:
        client.close()


def authenticate(client, username, password):

    login_response = client.post(
        "/RMS/v1/login",
        json={
            "username": username,
            "password": password,
        },
    )

    assert login_response.status_code == 200, login_response.text
    assert login_response.json()["Success"] is True

    otp_response = client.post(
        "/RMS/v1/verify_otp",
        json={
            "username": username,
            "otp_string": settings.otp,
        },
    )

    assert otp_response.status_code == 200, otp_response.text
    assert otp_response.json()["Success"] is True

    access_token = otp_response.json()["Data"]["access_token"]

    assert access_token

    client.set_headers({
        "Authorization": f"Bearer {access_token}"
    })

    return client


@pytest.fixture(scope="session")
def api_client():

    client = create_api_client()

    try:
        yield client
    finally:
        client.close()


@pytest.fixture(scope="session")
def authenticated_admin():

    client = create_api_client()

    try:
        authenticate(
            client,
            settings.username,
            settings.password
        )

        yield client
    finally:
        client.close()
