import pytest


@pytest.mark.api
def test_get_report_detail(ready_user_client, defined_report_by_client):
    report_id = defined_report_by_client["report_id"]

    response = ready_user_client.get(f"/RMS/v1/reports/{report_id}")

    assert response.status_code == 200, response.text

    body = response.json()
    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]
    assert data["report_id"] == report_id
    for field in ("report_title", "query", "description", "data_source", "report_category"):
        assert data[field] == defined_report_by_client[field]

    assert isinstance(data["report_category_title"], str)
    assert isinstance(data["is_active"], bool)
    assert isinstance(data["created_date"], str)
    assert isinstance(data["j_create_date"], str)
    assert isinstance(data["parameter"], dict)
    assert all(isinstance(value, str) for value in data["parameter"].values())

    data_source = data["data_source_details"]
    assert isinstance(data_source["data_source_id"], int)
    assert data_source["data_source_id"] == data["data_source"]
    assert isinstance(data_source["data_source_title"], str)
    assert isinstance(data_source["ip"], str)
    assert isinstance(data_source["port"], str)

    assert isinstance(data["created_by"], int)
    assert isinstance(data["modified_by"], int)
    assert isinstance(data["modified_date"], str)
    assert isinstance(data["j_modified_date"], str)
    assert isinstance(data["created_user_ip"], str)
