import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Get Report Form Options")
@allure.title("Get report form options successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_report_form_options(
    ready_user_client, defined_data_source_by_client, defined_report_category_by_client
):
    with allure.step("Send GET request"):
        response = ready_user_client.get("/RMS/v1/reports/form_options")

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate report form options response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report" / "get_form_options.json")
        except ValidationError:
            raise AssertionError("Report form options response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        data = body["Data"]

        data_sources = data["data_sources"]
        assert isinstance(data_sources, list)
        for source in data_sources:
            assert isinstance(source["data_source_id"], int)
            assert isinstance(source["data_source_title"], str)
            assert isinstance(source["ip"], str)
            assert isinstance(source["port"], str)
        assert any(
            source["data_source_id"] == defined_data_source_by_client["data_source_id"]
            and source["data_source_title"] == defined_data_source_by_client["data_source_title"]
            for source in data_sources
        )

        categories = data["report_categories"]
        assert isinstance(categories, list)
        for category in categories:
            assert isinstance(category["report_category_id"], int)
            assert isinstance(category["report_category_title"], str)
            assert isinstance(category["parent_category_id"], (int, type(None)))
        assert any(
            category["report_category_id"] == defined_report_category_by_client["report_category_id"]
            and category["report_category_title"] == defined_report_category_by_client["report_category_title"]
            for category in categories
        )
