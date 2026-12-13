import allure
import pytest

@pytest.mark.skip(reason="Test is under development")
@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Organization Reports")
@allure.story("Get Organization Report Form")
@allure.title("Get organization report form successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_organization_reports_form(
    ready_user_with_report_access, defined_report_by_client
):
    report = defined_report_by_client

    with allure.step("Get organization report form"):
        response = ready_user_with_report_access.get(
            f"/RMS/v1/organization_reports/{report['report_id']}"
        )
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

    with allure.step("Validate organization report form"):
        data = body["Data"]
        assert data["report_id"] == report["report_id"]
        assert data["report_title"] == report["report_title"]
        assert data["report_category"] == report["report_category"]
        assert isinstance(data["report_category_title"], str)
        assert isinstance(data["is_active"], bool)
        assert isinstance(data["created_date"], str)
        assert isinstance(data["j_create_date"], str)
        assert isinstance(data["description"], str)
        assert isinstance(data["parameters"], list)
        assert all(isinstance(parameter, dict) for parameter in data["parameters"])
        assert isinstance(data["columns"], list)
        assert all(isinstance(column, dict) for column in data["columns"])
