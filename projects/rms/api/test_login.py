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





@pytest.mark.api
def test_login_with_otp():

    client = APIClient(
        base_url=settings.api_base_url,
        timeout=settings.request_timeout,
    )

    headers = {
        "Accept": "application/json; version=v1",
        "Content-Type": "application/json",
        "accept-language": "fa",
    }

    try:
        # Step 1: Login
        login_response = client.post(
            "/RMS/v1/login",
            json={
                "username": settings.username,
                "password": settings.password,
            },
            headers=headers,
        )

        assert login_response.status_code == 200
        assert login_response.json()["Success"] is True

        # Step 2: Enter OTP
        # otp = input("Enter OTP: ").strip()
        otp = 123456

        # Step 3: Verify OTP
        otp_response = client.post(
            "/RMS/v1/verify_otp",
            json={
                "username": settings.username,
                "otp_string": otp,
            },
            headers=headers,
        )

        data = otp_response.json().get("Data")

        print("Data type:", type(data).__name__)

        if isinstance(data, dict):
            print("Data keys:", list(data.keys()))

        print(f"Status Code: {otp_response.status_code}")
        print("Response keys:", otp_response.json().keys())
        print("Cookie names:", list(client.session.cookies.keys()))

        assert otp_response.status_code == 200
        assert otp_response.json()["Success"] is True
        assert otp_response.json()["EniacResultCode"] == 0

    finally:
        client.close()