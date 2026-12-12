import allure
import pytest


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Organization Reports")
@allure.story("Get Organization Reports Tree")
@allure.title("Get organization reports tree successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_tree(ready_user_client):
    with allure.step("Send GET request"):
        response = ready_user_client.get("/RMS/v1/organization_reports/tree")

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]
        assert isinstance(data, dict)
        assert isinstance(data["report_categories"], list)

