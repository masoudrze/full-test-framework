import pytest
from core.data_generator import generate_user_identity
from .auth import authenticate, create_api_client


@pytest.fixture(scope="session")
def defined_user(authenticated_admin, role_with_permissions):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        **generate_user_identity(),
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

    defined_user["password"] = new_password
    return authenticate_defined_user




@pytest.fixture
def created_user_by_client(ready_user_client):

    payload = {
        "first_name": "QA",
        "last_name": "Test",
        **generate_user_identity(),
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
    defined_report_by_client,
    role_with_permissions,
):
    response = authenticated_admin.patch(
        f"/RMS/v1/users/{defined_user['user_id']}/access",
        json={
            "role_ids": [role_with_permissions["role_id"]],
            "report_category_ids": [defined_report_by_client["report_category"]],
            "report_ids": [defined_report_by_client["report_id"]],
        },
    )
    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True
    assert response.json()["EniacResultCode"] == 0
    access = response.json()["Data"]
    assert role_with_permissions["role_id"] in access["role_ids"]
    assert defined_report_by_client["report_category"] in access["report_category_ids"]
    assert defined_report_by_client["report_id"] in access["report_ids"]

    return authenticate(
        ready_user_client, defined_user["user_name"], defined_user["password"]
    )





@pytest.fixture(scope="session")
def user_without_permissions(authenticated_admin):

    from core.data_generator import generate_title

    role_response = authenticated_admin.post(
        "/RMS/v1/roles",
        json={"title": generate_title("NoPermission")},
    )

    assert role_response.status_code == 201, role_response.text

    role_id = role_response.json()["Data"]["role_id"]

    payload = {
        "first_name": "QA",
        "last_name": "NoPermission",
        **generate_user_identity(),
        "password": "Test@123456",
        "role_ids": [role_id],
    }

    response = authenticated_admin.post(
        "/RMS/v1/users",
        json=payload,
    )

    assert response.status_code == 201, response.text
    assert response.json()["Success"] is True

    return {
        "username": payload["user_name"],
        "password": payload["password"],
    }




@pytest.fixture(scope="session")
def user_with_limited_permissions(authenticated_admin):

    from core.data_generator import generate_title

    role_response = authenticated_admin.post(
        "/RMS/v1/roles",
        json={"title": generate_title("LimitedPermission")},
    )

    assert role_response.status_code == 201, role_response.text

    role_id = role_response.json()["Data"]["role_id"]

    permission_response = authenticated_admin.patch(
        f"/RMS/v1/roles/{role_id}/access",
        json={"permission_ids": [5]},
    )

    assert permission_response.status_code == 200, permission_response.text
    assert permission_response.json()["Success"] is True

    payload = {
        "first_name": "QA",
        "last_name": "LimitedPermission",
        **generate_user_identity(),
        "password": "Test@123456",
        "role_ids": [role_id],
    }

    response = authenticated_admin.post(
        "/RMS/v1/users",
        json=payload,
    )

    assert response.status_code == 201, response.text
    assert response.json()["Success"] is True

    client = create_api_client()

    try:
        authenticate(
            client,
            payload["user_name"],
            payload["password"],
        )

        response = client.post(
            "/RMS/v1/change_password",
            json={
                "old_password": payload["password"],
                "new_password": "Aa123456",
                "confirm_new_password": "Aa123456",
            },
        )

        assert response.status_code == 200, response.text
        assert response.json()["Success"] is True

        yield client

    finally:
        client.close()