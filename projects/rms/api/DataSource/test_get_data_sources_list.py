import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Get Data Source List")
@allure.title("Get Data Source List successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_data_sources(ready_user_client):

    with allure.step("Send GET request"):
        response = ready_user_client.get("/RMS/v1/data_source")

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate data source list response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "data_source" / "get_list.json")
        except ValidationError:
            raise AssertionError("Data source list response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["count"], int)
        assert data["count"] >= 0

        assert "next" in data
        assert "previous" in data

        data_sources = data["results"]

        assert isinstance(data_sources, list)
        assert len(data_sources) <= data["count"]

        for data_source in data_sources:

            assert isinstance(data_source["data_source_id"], int)
            assert data_source["data_source_id"] > 0
            assert isinstance(data_source["data_source_title"], str)
            assert isinstance(data_source["ip"], str)
            assert isinstance(data_source["port"], str)
            assert isinstance(data_source["user_name"], str)
            assert isinstance(data_source["service_name"], str)
            assert isinstance(data_source["j_create_date"], str)
            assert isinstance(data_source["is_active"], bool)

            assert "password" not in data_source

        data_source_ids = [
            ds["data_source_id"] for ds in data_sources
        ]

        assert len(data_source_ids) == len(set(data_source_ids))


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Data Source')
@allure.story('Get Data Source List')
@allure.title('Defined data source exists in list')
@allure.severity(allure.severity_level.NORMAL)
def test_defined_data_source_exists_in_list(
    authenticated_admin,
    defined_data_source_by_client
):

    with allure.step("Prepare test data"):
        url = "/RMS/v1/data_source"
        found_data_source = None

    with allure.step("Search paginated API results"):
        while url:

            response = authenticated_admin.get(url)

            assert response.status_code == 200, response.text

            data = response.json()["Data"]

            print("Expected ID:", defined_data_source_by_client["data_source_id"])
            print("Count:", data["count"])
            print(
                "Data Source IDs:",
                [ds["data_source_id"] for ds in data["results"]]
            )

            found_data_source = next(
                (
                    ds for ds in data["results"]
                    if ds["data_source_id"] == defined_data_source_by_client["data_source_id"]
                ),
                None
            )

            if found_data_source is not None:
                break

            url = data["next"]

    with allure.step("Validate response data"):
        assert found_data_source is not None, "Defined data source not found"

        for field in [
            "data_source_title",
            "ip",
            "port",
            "user_name",
            "service_name",
            "is_active"
        ]:
            assert found_data_source[field] == defined_data_source_by_client[field], field
