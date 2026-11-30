import pytest
from uuid import uuid4
from core.data_generator import generate_national_code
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





@pytest.fixture
def created_user(authenticated_client):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        "national_code": generate_national_code(),
        "mobile": "09127712038",
        "user_name": f"qa_{uuid4().hex[:8]}",
        "password": "Test@123456",
        "role_ids": [81]
    }

    response = authenticated_client.post(
        "/RMS/v1/users",
        json=payload
    )

    assert response.status_code == 201, response.text
    assert response.json()["Success"] is True

    return {
        **payload,
        "user_id": response.json()["Data"]["user_id"]
    }
    