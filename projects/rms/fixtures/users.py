import pytest
from uuid import uuid4
from core.data_generator import generate_national_code,generate_mobile
from .auth import authenticate, create_api_client


@pytest.fixture(scope="session")
def defined_user(authenticated_admin, role_with_permissions):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        "national_code": generate_national_code(),
        "mobile": generate_mobile(),
        "user_name": f"qa_{uuid4().hex[:8]}",
        "password": "Test@123456",
        "role_ids": [role_with_permissions["role_id"]]
    }

    response = authenticated_admin.post(
        "/RMS/v1/users",
        json=payload
    )

    assert response.status_code == 201, response.text
    assert response.json()["Success"] is True

    return {
        **response.json()["Data"],
        "user_name": payload["user_name"],
        "password": payload["password"]
    }


@pytest.fixture(scope="session")
def authenticate_defined_user(api_client, defined_user):

    return authenticate(
        api_client,
        defined_user["user_name"],
        defined_user["password"]
    )


@pytest.fixture(scope="session")
def ready_user_client(authenticate_defined_user, defined_user):

    new_password = "Aa123456"

    response = authenticate_defined_user.post(
        "/RMS/v1/change_password",
        json={
            "old_password": defined_user["password"],
            "new_password": new_password,
            "confirm_new_password": new_password
        }
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    return authenticate_defined_user




@pytest.fixture
def created_user_by_client(ready_user_client):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        "national_code": generate_national_code(),
        "mobile": generate_mobile(),
        "user_name": f"qa_{uuid4().hex[:8]}",
        "password": "Test@123456",
        "role_ids": [1]
    }

    response = ready_user_client.post(
        "/RMS/v1/users",
        json=payload
    )

    assert response.status_code == 201, response.text
    assert response.json()["Success"] is True

    return response.json()["Data"]


@pytest.fixture
def independent_user_client(created_user_by_client):

    client = create_api_client()

    try:
        authenticate(
            client,
            created_user_by_client["user_name"],
            "Test@123456"
        )

        yield client

    finally:
        client.close()




@pytest.fixture
def ready_user_with_report_access(
    ready_user_client,
    authenticated_admin,
    defined_user,
    defined_report_by_client
):
    user_id = defined_user["user_id"]
    report_id = defined_report_by_client["report_id"]
    category_id = defined_report_by_client["report_category"]

    url = f"/RMS/v1/users/{user_id}/access"

    response = authenticated_admin.get(url)

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    data = response.json()["Data"]

    original_access = {
        "role_ids": data["role_ids"],
        "permission_ids": data["permission_ids"],
        "report_category_ids": data["report_category_ids"],
        "report_ids": data["report_ids"]
    }

    payload = {
        **original_access,
        "report_category_ids": list(
            set(data["report_category_ids"]) | {category_id}
        ),
        "report_ids": list(
            set(data["report_ids"]) | {report_id}
        )
    }

    try:
        response = authenticated_admin.patch(url, json=payload)

        assert response.status_code == 200, response.text
        assert response.json()["Success"] is True
        assert response.json()["EniacResultCode"] == 0

        yield ready_user_client

    finally:
        response = authenticated_admin.patch(
            url,
            json=original_access
        )

        assert response.status_code == 200, response.text
        assert response.json()["Success"] is True