import json

import allure
import pytest


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Audit Log")
@allure.story("Get Audit Log Detail")
@allure.title("Get audit log detail successfully")
def test_get_audit_log_detail(ready_user_client):
    with allure.step("Get the last record from the audit log list"):
        response = ready_user_client.get("/RMS/v1/audit_log")
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        logs = body["Data"]["results"]
        assert logs, "Audit log list is empty"
        last_log = logs[-1]

    with allure.step("Get and validate audit log detail"):
        response = ready_user_client.get(
            f"/RMS/v1/audit_log/{last_log['audit_log_id']}"
        )
        assert response.status_code == 200, response.text
        body = response.json()
        print("Audit log detail:")
        print(json.dumps(body, ensure_ascii=False, indent=2))
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        data = body["Data"]

        for field in (
            "audit_log_id",
            "role_name",
            "user_full_name",
            "description",
            "service_name",
            "action_type_name",
            "action_type",
            "j_create_date",
        ):
            assert data[field] == last_log[field], field
