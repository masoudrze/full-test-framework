import pytest

@pytest.mark.api
def test_change_password(defined_user, authenticate_defined_user):

    new_password = "Aa123456"

    payload = {
        "old_password": defined_user["password"],
        "new_password": new_password,
        "confirm_new_password": new_password
    }

    response = authenticate_defined_user.post(
        "/RMS/v1/change_password",
        json=payload
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True