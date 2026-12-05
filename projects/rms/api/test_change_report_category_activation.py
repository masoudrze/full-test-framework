import pytest


@pytest.mark.api
def test_deactive_report_category(ready_user_client,defined_report_category):
    report_category_id = defined_report_category["report_category_id"]
    is_active = False

    response = ready_user_client.patch(
        f"/RMS/v1/report_categories/{report_category_id}/change_activation",
        json={"is_active" : is_active}
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert data["is_active"] == is_active







@pytest.mark.api
def test_active_report_category(ready_user_client,defined_report_category):
    report_category_id = defined_report_category["report_category_id"]
    is_active = True

    response = ready_user_client.patch(
        f"/RMS/v1/report_categories/{report_category_id}/change_activation",
        json={"is_active" : is_active}
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert data["is_active"] == is_active