import pytest
import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from core.data_generator import generate_title
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Edit Report Category")
@allure.title("Edit report category successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_edit_report_category(ready_user_client,defined_report_category):
    with allure.step("Prepare test data"):
        report_category_id = defined_report_category["report_category_id"]
        report_category_title = generate_title("Edited-Report-Category")
        parent_category_id = None

    with allure.step("Send PATCH request"):
        response = ready_user_client.patch(
            f"/RMS/v1/report_categories/{report_category_id}",
            json={"report_category_title": report_category_title,
                  "parent_category_id": parent_category_id
                  },
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate updated report category response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report_category" / "update.json")
        except ValidationError:
            raise AssertionError("Updated report category response does not match its JSON schema") from None

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["report_category_id"], int)
        assert data["report_category_id"] > 0
        assert data["report_category_title"] == report_category_title
        assert data["parent_category_id"] == parent_category_id
