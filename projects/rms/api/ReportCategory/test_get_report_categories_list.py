import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR

@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Get Report Categories list")
@allure.title("Get report categories list successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_report_categories(ready_user_client):

    with allure.step("Send GET request"):
        response = ready_user_client.get("/RMS/v1/report_categories")

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate report category list response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report_category" / "get_list.json")
        except ValidationError:
            raise AssertionError("Report category list response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["count"], int)
        assert data["count"] >= 0

        assert "next" in data
        assert "previous" in data

        categories = data["results"]

        assert isinstance(categories, list)
        assert len(categories) <= data["count"]

        for category in categories:

            assert isinstance(category["report_category_id"], int)
            assert category["report_category_id"] > 0
            assert isinstance(category["report_category_title"], str)
            assert isinstance(category["is_active"], bool)
            assert isinstance(category["created_date"], str)
            assert isinstance(category["j_create_date"], str)
            assert isinstance(category["parent_category_name"], (str, type(None)))

        category_ids = [
            category["report_category_id"] for category in categories
        ]

        assert len(category_ids) == len(set(category_ids))


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Report Category')
@allure.story('Get Report Category List')
@allure.title('Defined report category exists in list')
@allure.severity(allure.severity_level.NORMAL)
def test_defined_report_category_exists_in_list(
    ready_user_client,
    defined_report_category_by_client
):

    with allure.step("Prepare test data"):
        url = "/RMS/v1/report_categories"
        found_category = None

    with allure.step("Search paginated API results"):
        while url:

            response = ready_user_client.get(url)

            assert response.status_code == 200, response.text

            data = response.json()["Data"]

            print("Expected ID:", defined_report_category_by_client["report_category_id"])
            print("Count:", data["count"])
            print(
                "Category IDs:",
                [c["report_category_id"] for c in data["results"]]
            )

            found_category = next(
                (
                    category for category in data["results"]
                    if category["report_category_id"]
                    == defined_report_category_by_client["report_category_id"]
                ),
                None
            )

            if found_category is not None:
                break

            url = data["next"]

    with allure.step("Validate response data"):
        assert found_category is not None, "Defined report category not found"

        for field in [
            "report_category_title",
            "is_active"
        ]:
            # assert found_category[field] == defined_report_category_by_client[field], field


            assert found_category["report_category_id"] == defined_report_category_by_client["report_category_id"]

            assert found_category["report_category_title"] == defined_report_category_by_client["report_category_title"]

            assert found_category["is_active"] is True
