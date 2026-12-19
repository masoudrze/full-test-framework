import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR
from core.data_generator import generate_title

import pytest


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Report')
@allure.story('Edit Report')
@allure.title('Edit report successfully')
@allure.severity(allure.severity_level.NORMAL)
def test_edit_report(ready_user_client, defined_report_by_client):
    report = defined_report_by_client
    report_id = report["report_id"]
    payload = {
        "report_title": generate_title("Edited-Report"),
        "query": report["query"] + " ",
        "parameter": report["parameter"],
        "description": "Updated report description",
        "data_source": report["data_source"],
        "report_category": report["report_category"],
    }

    response = ready_user_client.patch(
        f"/RMS/v1/reports/{report_id}", json=payload
    )

    assert response.status_code == 200, response.text

    with allure.step("Validate updated report response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report" / "update.json")
        except ValidationError:
            raise AssertionError("Updated report response does not match its JSON schema") from None
    body = response.json()
    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]
    assert data["report_id"] == report_id
    for field, expected in payload.items():
        assert data[field] == expected
    assert data["is_active"] is True
