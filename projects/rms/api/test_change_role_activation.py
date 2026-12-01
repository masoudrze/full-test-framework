import pytest


@pytest.mark.api
def test_change_role_activation(authenticated_client,defined_role):
    role_id = defined_role["role_id"]
    is_active = False

    response = authenticated_client.patch(
        f"/RMS/v1/roles/{role_id}/change_activation",
        json={"is_active" : is_active}
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert data["is_active"] == is_active
