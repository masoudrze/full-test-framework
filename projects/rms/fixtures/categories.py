import pytest
from uuid import uuid4


@pytest.fixture
def defined_report_category(authenticated_client):

    report_category_title = f"QA-Report-Category-{uuid4().hex[:8]}"

    response = authenticated_client.post(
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