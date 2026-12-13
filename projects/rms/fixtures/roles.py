import pytest
from core.data_generator import generate_title



@pytest.fixture(scope="session")
def defined_role(authenticated_admin):

    title = generate_title("Role")

    response = authenticated_admin.post(
        "/RMS/v1/roles",
        json={"title": title},
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]


@pytest.fixture(scope="session")
def role_with_permissions(authenticated_admin, defined_role):

    role_id = defined_role["role_id"]
    permission_ids = [5,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46]

    response = authenticated_admin.patch(
        f"/RMS/v1/roles/{role_id}/access",
        json={"permission_ids": permission_ids}
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    return defined_role





@pytest.fixture(scope="session")
def defined_role_by_client(ready_user_client):

    title = generate_title("Role")

    response = ready_user_client.post(
        "/RMS/v1/roles",
        json={"title": title},
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]



@pytest.fixture(scope="session")
def role_with_permissions_by_client(ready_user_client, defined_role_by_client):

    role_id = defined_role_by_client["role_id"]
    permission_ids = [5,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46]

    response = ready_user_client.patch(
        f"/RMS/v1/roles/{role_id}/access",
        json={"permission_ids": permission_ids}
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    return defined_role_by_client