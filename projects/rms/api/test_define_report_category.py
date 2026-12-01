import pytest
from uuid import uuid4


@pytest.mark.api
def test_define_report_category(authenticated_client):

    report_category_title = f"QA-Report-Category-{uuid4().hex[:8]}"
    parent_category_id = None

    response = authenticated_client.post(
        "/RMS/v1/report_categories",
        json={"report_category_title": report_category_title,
              "parent_category_id": parent_category_id
              },
    )

    assert response.status_code == 201, response.text


    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert isinstance(data["report_category_id"], int)
    assert data["report_category_id"] > 0
    assert data["report_category_title"] == report_category_title
    assert data["parent_category_id"] == parent_category_id





@pytest.mark.api
def test_define_report_category_with_parent(authenticated_client,defined_report_category):
    parent_category_id = defined_report_category["report_category_id"]
    report_category_title = f"QA-Report-Category-with-parent-{uuid4().hex[:8]}"

    response = authenticated_client.post(
        "/RMS/v1/report_categories",
        json={"report_category_title": report_category_title,
              "parent_category_id": parent_category_id
              },
    )

    assert response.status_code == 201, response.text


    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert isinstance(data["report_category_id"], int)
    assert data["report_category_id"] > 0
    assert data["report_category_title"] == report_category_title
    assert data["parent_category_id"] == parent_category_id