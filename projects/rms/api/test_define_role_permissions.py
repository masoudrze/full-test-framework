import pytest


@pytest.mark.api
def test_define_role_permissions(authenticated_client, defined_role):

    role_id = defined_role["role_id"]
    permission_ids = [4, 5, 6]

    response = authenticated_client.patch(
        f"/RMS/v1/roles/{role_id}/access",
        json={"permission_ids": permission_ids}
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert data["role_id"] == role_id
    assert set(data["permission_ids"]) == set(permission_ids)