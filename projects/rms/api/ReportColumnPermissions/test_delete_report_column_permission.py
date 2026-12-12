import allure
import pytest

@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Column Permissions")
@allure.story("Delete Report Column Permission")
@allure.title("Delete report column permission successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_report_column_permissions(
    ready_user_client, defined_report_column_permission_by_client
):
    permission_id = defined_report_column_permission_by_client[
        "report_column_permission_id"
    ]

    with allure.step("Delete report column permission"):
        response = ready_user_client.delete(
            f"/RMS/v1/report_column_permissions/{permission_id}"
        )
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert body["Data"] == {}
