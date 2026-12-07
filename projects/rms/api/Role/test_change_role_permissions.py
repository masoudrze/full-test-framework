import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Change Role Permissions")
@allure.title("Change Role permissions successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_change_role_permissions(
    ready_user_client,
    role_with_permissions_by_client
):

    with allure.step("Prepare test data"):
        role_id = role_with_permissions_by_client["role_id"]

        url = f"/RMS/v1/roles/{role_id}/access"

    # Get original permissions
    with allure.step("Send GET request"):
        response = ready_user_client.get(url)

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        original_permission_ids = response.json()["Data"]["permission_ids"]

        permission_ids = [4, 5, 6, 7]

        assert set(original_permission_ids) != set(permission_ids)

    with allure.step("Send PATCH request"):
        try:

            # Change permissions
            response = ready_user_client.patch(
                url,
                json={"permission_ids": permission_ids}
            )

            assert response.status_code == 200, response.text

            body = response.json()

            assert body["Success"] is True
            assert body["EniacResultCode"] == 0

            data = body["Data"]

            assert data["role_id"] == role_id

            assert isinstance(data["permissions"], list)
            assert isinstance(data["permission_ids"], list)

            assert set(data["permission_ids"]) == set(permission_ids)

            available_permission_ids = {
                permission["permission_id"]
                for permission in data["permissions"]
    }

            assert set(permission_ids).issubset(available_permission_ids)

            # Verify saved permissions
            response = ready_user_client.get(url)

            assert response.status_code == 200, response.text

            data = response.json()["Data"]

            assert set(data["permission_ids"]) == set(permission_ids)

        finally:

            # Restore original permissions
            response = ready_user_client.patch(
                url,
                json={"permission_ids": original_permission_ids}
            )

            assert response.status_code == 200, response.text
            assert response.json()["Success"] is True