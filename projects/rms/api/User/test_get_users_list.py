import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Get User list")
@allure.title("Get User List successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_users(ready_user_client):

    with allure.step("Send GET request"):
        response = ready_user_client.get("/RMS/v1/users")

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["count"], int)
        assert data["count"] >= 0

        assert "next" in data
        assert "previous" in data

        users = data["results"]

        assert isinstance(users, list)
        assert len(users) <= data["count"]

        for user in users:

            assert isinstance(user["user_id"], int)
            assert user["user_id"] > 0
            assert isinstance(user["first_name"], str)
            assert isinstance(user["last_name"], str)
            assert isinstance(user["national_code"], str)
            assert isinstance(user["mobile"], str)
            assert isinstance(user["user_name"], str)
            assert isinstance(user["is_active"], bool)
            assert isinstance(user["roles"], list)
            assert isinstance(user["j_create_date"], str)
            assert isinstance(user["created_date"], str)

            assert all(isinstance(role, str) for role in user["roles"])
            assert "password" not in user

        user_ids = [user["user_id"] for user in users]

        assert len(user_ids) == len(set(user_ids))





@pytest.mark.api
def test_defined_user_exists_in_list(
    ready_user_client,
    created_user_by_client
):

    with allure.step("Prepare test data"):
        url = "/RMS/v1/users"
        found_user = None

    with allure.step("Search paginated API results"):
        while url:

            response = ready_user_client.get(url)

            assert response.status_code == 200, response.text

            data = response.json()["Data"]

            print("Expected ID:", created_user_by_client["user_id"])
            print("Count:", data["count"])
            print("User IDs:", [u["user_id"] for u in data["results"]])

            found_user = next(
                (
                    user for user in data["results"]
                    if user["user_id"] == created_user_by_client["user_id"]
                ),
                None
            )

            if found_user is not None:
                break

            url = data["next"]

    with allure.step("Validate response data"):
        assert found_user is not None, "Defined user not found"

        for field in [
            "first_name",
            "last_name",
            "national_code",
            "mobile",
            "user_name"
        ]:
            assert found_user[field] == created_user_by_client[field], field