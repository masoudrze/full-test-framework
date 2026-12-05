import pytest

@pytest.mark.api
def test_change_password(ready_user_client):

    new_password = "Aa1234567"

    payload = {
        "old_password": "Aa123456",
        "new_password": new_password,
        "confirm_new_password": new_password
    }

    response = ready_user_client.post(
        "/RMS/v1/change_password",
        json=payload
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True