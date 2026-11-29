import pytest
from pathlib import Path
from core.assertions import assert_json_schema


SCHEMA_PATH = (
    Path(__file__).resolve().parents[1]
    / "schemas"
    / "dashboard.json"
)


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
    assert_json_schema(response.json(), SCHEMA_PATH)
    data = response.json()

    print("Response:", data)