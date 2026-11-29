import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_get_dashboard(authenticated_client):

    response = authenticated_client.get(
        "/RMS/v1/dashboard_reports",
        params={
            "format": "json",
            "limit": 10,
            "offset": 0,
        },
    )

    assert response.status_code == 200

    data = response.json()

    print("Response:", data)