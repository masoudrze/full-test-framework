import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Get Report Category Detail")
@allure.title("Get report category detail successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_report_category_detail(
    ready_user_client,
    defined_report_category_by_client
):

    with allure.step("Prepare test data"):
        report_category_id = defined_report_category_by_client["report_category_id"]

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/report_categories/{report_category_id}"
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate report category detail response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report_category" / "get_detail.json")
        except ValidationError:
            raise AssertionError("Report category detail response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["report_category_id"], int)
        assert data["report_category_id"] == report_category_id

        assert isinstance(data["report_category_title"], str)
        assert data["report_category_title"] == defined_report_category_by_client["report_category_title"]

        assert isinstance(data["is_active"], bool)
        assert data["is_active"] is True

        assert isinstance(data["created_date"], str)
        assert isinstance(data["j_create_date"], str)

        assert isinstance(data["created_by"], int)
        assert isinstance(data["created_by_name"], str)
        assert isinstance(data["created_user_ip"], str)

        assert isinstance(data["modified_by"], (int, type(None)))
        assert isinstance(data["modified_date"], (str, type(None)))
        assert isinstance(data["j_modified_date"], (str, type(None)))
        assert isinstance(data["modified_by_name"], (str, type(None)))

        assert isinstance(data["parent_category_name"], (str, type(None)))
        assert data["parent_category_id"] is None
