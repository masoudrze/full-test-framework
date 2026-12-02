import pytest
from uuid import uuid4


@pytest.fixture
def defined_data_source(authenticated_client):

    data_source_title = f"QA-DataSource-{uuid4().hex[:8]}"

    response = authenticated_client.post(
        "/RMS/v1/data_source",
        json={
            "data_source_title": data_source_title,
            "ip": "192.168.1.1",
            "port": "1234",
            "user_name": "user",
            "password": "password",
            "service_name": "service_name"
        },
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]