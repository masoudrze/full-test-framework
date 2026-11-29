import pytest
from core.config import settings






@pytest.mark.smoke
@pytest.mark.api
def test_login_with_otp(api_client):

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

    body = otp_response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0
    assert body["Data"]["access_token"]
    assert body["Data"]["refresh_token"]