import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Report')
@allure.story('Get Report Detail')
@allure.title('Get report detail successfully')
@allure.severity(allure.severity_level.NORMAL)
def test_get_report_detail(ready_user_client, defined_report_by_client):
    report_id = defined_report_by_client["report_id"]

    response = ready_user_client.get(f"/RMS/v1/reports/{report_id}")


##############################################################################
    def normalize_text(text):
        return text.replace("ي", "ی").replace("ك", "ک")
##############################################################################


    assert response.status_code == 200, response.text

    with allure.step("Validate report detail response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "report" / "get_detail.json")
        except ValidationError:
            raise AssertionError("Report detail response does not match its JSON schema") from None

    body = response.json()
    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]
    assert data["report_id"] == report_id
    # for field in ("report_title", "query", "description", "data_source", "report_category"):
    #     assert data[field] == defined_report_by_client[field]

##############################################################################
    for field in ("report_title", "query", "data_source", "report_category"):
        assert data[field] == defined_report_by_client[field]

    assert normalize_text(data["description"]) == normalize_text(
        defined_report_by_client["description"]
    )
##############################################################################

    # assert isinstance(data["report_category_title"], str)
    # assert isinstance(data["is_active"], bool)
    # assert isinstance(data["created_date"], str)
    # assert isinstance(data["j_create_date"], str)
    # assert isinstance(data["parameter"], list)
    # assert all(isinstance(value, str) for value in data["parameter"].values())

    assert isinstance(data["parameter"], list)

    for parameter in data["parameter"]:
        assert isinstance(parameter, dict)
        assert isinstance(parameter["parameter_type"], str)
        assert isinstance(parameter["parameter_persian_title"], str)
        assert isinstance(parameter["parameter_english_title"], str)
        assert isinstance(parameter["required"], bool)

    assert data["parameter"] == defined_report_by_client["parameter"]

    data_source = data["data_source_details"]
    assert isinstance(data_source["data_source_id"], int)
    assert data_source["data_source_id"] == data["data_source"]
    assert isinstance(data_source["data_source_title"], str)
    assert isinstance(data_source["ip"], str)
    assert isinstance(data_source["port"], str)

    assert isinstance(data["created_by"], int)
    assert isinstance(data["modified_by"], (int, type(None)))
    assert isinstance(data["modified_date"], str)
    assert isinstance(data["j_modified_date"], str)
    assert isinstance(data["created_user_ip"], str)
