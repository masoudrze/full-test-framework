import pytest
from core.data_generator import generate_title

from core.config import settings


@pytest.fixture
def defined_data_source(authenticated_admin):

    data_source_title = generate_title("DataSource")

    response = authenticated_admin.post(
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





@pytest.fixture
def defined_data_source_by_client(ready_user_client):

    data_source_title = generate_title("DataSource")

    response = ready_user_client.post(
        "/RMS/v1/data_source",
        json={
            "data_source_title": data_source_title,
            "ip": settings.data_source_ip,
            "port": settings.data_source_port,
            "user_name": settings.data_source_username,
            "password": settings.data_source_password,
            "service_name": settings.data_source_service_name
        },
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]
