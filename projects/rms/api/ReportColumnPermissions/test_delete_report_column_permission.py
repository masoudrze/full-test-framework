import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Column Permissions")
@allure.story("Delete Report Column Permission")
@allure.title("Delete report column permission successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_report_column_permissions(
    ready_user_client,
    defined_report_column_permission_by_client
):

    with allure.step("Prepare test data"):
        permission_id = defined_report_column_permission_by_client[
            "report_column_permission_id"
        ]

        url = f"/RMS/v1/report_column_permissions/{permission_id}"

    with allure.step("Send DELETE request"):
        response = ready_user_client.delete(url)

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 204, response.text

    with allure.step("Validate empty response body"):
        assert len(response.content) == 0