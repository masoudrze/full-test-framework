import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_logout(ready_user_client):

    response = ready_user_client.post(
        "/RMS/v1/logout",
    )

    assert response.status_code == 200