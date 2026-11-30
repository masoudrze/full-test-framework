import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_logout(authenticated_client):

    response = authenticated_client.post(
        "/RMS/v1/logout",
    )

    assert response.status_code == 200