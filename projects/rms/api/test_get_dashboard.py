import pytest
import allure
from pathlib import Path
from core.assertions import assert_json_schema


SCHEMA_PATH = (
    Path(__file__).resolve().parents[1]
    / "schemas"
    / "dashboard.json"
)


@pytest.mark.api
@pytest.mark.smoke
@allure.epic("RMS")
@allure.feature("Dashboard")
@allure.story("Get Dashboard")
@allure.title("Get dashboard information successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_dashboard(ready_user_client):

    response = ready_user_client.get(
        "/RMS/v1/dashboard_reports",
        params={
            "format": "json",
            "limit": 10,
            "offset": 0,
        },
    )

    assert response.status_code == 200
    assert_json_schema(response.json(), SCHEMA_PATH)
