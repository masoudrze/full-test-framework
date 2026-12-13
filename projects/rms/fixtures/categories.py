import pytest
from core.data_generator import generate_title


@pytest.fixture
def defined_report_category(authenticated_admin):

    report_category_title = generate_title("Report-Category")

    response = authenticated_admin.post(
        "/RMS/v1/report_categories",
        json={
            "report_category_title": report_category_title,
            "parent_category_id": None
        },
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]




@pytest.fixture
def defined_report_category_by_client(ready_user_client):

    report_category_title = generate_title("Report-Category")

    response = ready_user_client.post(
        "/RMS/v1/report_categories",
        json={
            "report_category_title": report_category_title,
            "parent_category_id": None
        },
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]