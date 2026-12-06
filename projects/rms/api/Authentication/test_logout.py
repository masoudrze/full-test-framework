import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_logout(independent_user_client):

    response = independent_user_client.post(
        "/RMS/v1/logout",
    )

    assert response.status_code == 200