import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Change User Permissions")
@allure.title("Change User permissions successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_change_user_permissions(
    ready_user_client,
    created_user_by_client
):

    with allure.step("Prepare test data"):
        user_id = created_user_by_client["user_id"]

        url = f"/RMS/v1/users/{user_id}/access"

    # Get current permissions
    with allure.step("Send GET request"):
        response = ready_user_client.get(url)

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        original_data = response.json()["Data"]

        payload = {
            "role_ids": original_data["role_ids"],
            "permission_ids": [4, 5, 6, 7, 8],
            "report_category_ids": [2],
            "report_ids": [1]
        }

        assert any(
            set(original_data[field]) != set(expected)
            for field, expected in payload.items()
        )

    # Change user permissions
    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            url,
            json=payload
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["user_id"] == user_id

        for field, expected in payload.items():

            assert isinstance(data[field], list)
            assert set(data[field]) == set(expected)
            assert len(data[field]) == len(expected)

    # Verify saved permissions
    with allure.step("Send GET request"):
        response = ready_user_client.get(url)

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["user_id"] == user_id

        for field, expected in payload.items():
            assert set(data[field]) == set(expected), (
                f"{field}: Expected {expected}, "
                f"Received {data[field]}"
            )