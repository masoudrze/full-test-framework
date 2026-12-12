import pytest


def _define_report_column_permission(client, report, user):
    response = client.post(
        "/RMS/v1/report_column_permissions",
        json={
            "report_id": report["report_id"],
            "user_id": user["user_id"],
            "columns": ["MODIFIED_DATE", "CREATED_USER_IP", "CREATED_BY"],
        },
    )

    assert response.status_code == 201, response.text
    body = response.json()
    assert body["Success"] is True
    assert body["EniacResultCode"] == 0
    return body["Data"]


@pytest.fixture
def defined_report_column_permission(authenticated_admin, defined_report, defined_user):
    return _define_report_column_permission(authenticated_admin, defined_report, defined_user)


@pytest.fixture
def defined_report_column_permission_by_client(
    ready_user_client, defined_report_by_client, defined_user
):
    return _define_report_column_permission(
        ready_user_client, defined_report_by_client, defined_user
    )
