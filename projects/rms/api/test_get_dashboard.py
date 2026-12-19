import pytest
import allure
from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


SCHEMA_PATH = SCHEMAS_DIR / "dashboard" / "get_dashboard.json"


@pytest.mark.api
@pytest.mark.smoke
@allure.epic("RMS")
@allure.feature("Dashboard")
@allure.story("Get Dashboard")
@allure.title("Get dashboard information successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_dashboard(ready_user_client):

    with allure.step("Send GET dashboard request"):
        response = ready_user_client.get(
            "/RMS/v1/dashboard_reports",
            params={
                "format": "json",
                "limit": 10,
                "offset": 0,
            },
        )
    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200
    with allure.step("Validate response JSON schema"):
        assert_json_schema(response.json(), SCHEMA_PATH)
