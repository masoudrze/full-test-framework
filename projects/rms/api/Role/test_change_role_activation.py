import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Deactivate Role")
@allure.title("Deactivate Role successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_deactive_role(ready_user_client,role_with_permissions_by_client):
    role_id = role_with_permissions_by_client["role_id"]
    is_active = False

    response = ready_user_client.patch(
        f"/RMS/v1/roles/{role_id}/change_activation",
        json={"is_active" : is_active}
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert data["is_active"] == is_active












@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Activate Role")
@allure.title("Activate Role successfully")
def test_active_role(ready_user_client,role_with_permissions_by_client):
    role_id = role_with_permissions_by_client["role_id"]
    is_active = True

    response = ready_user_client.patch(
        f"/RMS/v1/roles/{role_id}/change_activation",
        json={"is_active" : is_active}
    )

    assert response.status_code == 200, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert data["is_active"] == is_active
