import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Deactivate Report Category")
@allure.title("Deactivate report category successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_deactive_report_category(ready_user_client,defined_report_category):
    with allure.step("Prepare test data"):
        report_category_id = defined_report_category["report_category_id"]
        is_active = False

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/report_categories/{report_category_id}/change_activation",
            json={"is_active" : is_active}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["is_active"] == is_active







@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("activate Report Category")
@allure.title("activate report category successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_active_report_category(ready_user_client,defined_report_category):
    with allure.step("Prepare test data"):
        report_category_id = defined_report_category["report_category_id"]
        is_active = True

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/report_categories/{report_category_id}/change_activation",
            json={"is_active" : is_active}
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["is_active"] == is_active