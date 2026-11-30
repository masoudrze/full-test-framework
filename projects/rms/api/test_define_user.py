import pytest
from uuid import uuid4
from core.data_generator import generate_national_code


@pytest.mark.api
def test_define_user(authenticated_client):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        "national_code": generate_national_code(),
        "mobile": "09127712038",
        "user_name": f"qa_{uuid4().hex[:8]}",
        "password": "Test@123456",
        "role_ids": [1]
    }

    response = authenticated_client.post(
        "/RMS/v1/users",
        json=payload,
    )

    assert response.status_code == 201, response.text

    print(response.json())