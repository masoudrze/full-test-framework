import pytest
from uuid import uuid4


@pytest.fixture
def defined_role(authenticated_client):

    title = f"QA-Role-{uuid4().hex[:8]}"

    response = authenticated_client.post(
        "/RMS/v1/roles",
        json={"title": title},
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]


@pytest.fixture
def role_with_permissions(authenticated_client, defined_role):

    role_id = defined_role["role_id"]
    permission_ids = list(range(4, 47))

    response = authenticated_client.patch(
        f"/RMS/v1/roles/{role_id}/access",
        json={"permission_ids": permission_ids}
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True

    return defined_role