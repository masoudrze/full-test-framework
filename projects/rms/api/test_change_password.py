import pytest


@pytest.mark.api
def test_change_password(defined_user,api_client):

    new_password = "Aa123456"

    payload = {
        "old_password": "Test@123456",
        "new_password": new_password,
        "confirm_new_password": new_password
    }

    response = api_client.post(
        "/RMS/v1/change_password",
        json=payload
    )

    assert response.status_code == 200, response.text

    print(response.json())