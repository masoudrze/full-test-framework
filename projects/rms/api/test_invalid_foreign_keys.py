import pytest
import allure

from core.data_generator import generate_title, generate_user_identity
from projects.rms.assertions.api_assertions import assert_error_response


INVALID_ID = 999999999

pytestmark = [
    pytest.mark.api,
    pytest.mark.negative,
]


@allure.epic("RMS")
@allure.feature("User")
@allure.story("Invalid Foreign Keys")
@allure.title("Define user with non-existent role")
@allure.severity(allure.severity_level.NORMAL)
def test_define_user_invalid_role(ready_user_client):

    with allure.step("Prepare user with invalid role ID"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [INVALID_ID],
        }

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )

@pytest.mark.skip(reason="Waiting for SN-19599 Jira bag task")
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Invalid Foreign Keys")
@allure.title("Define category with non-existent parent")
@allure.severity(allure.severity_level.NORMAL)
def test_define_category_invalid_parent(ready_user_client):

    with allure.step("Prepare category with invalid parent ID"):
        payload = {
            "report_category_title": generate_title("Report-Category"),
            "parent_category_id": INVALID_ID,
        }

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/report_categories",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )


@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Invalid Foreign Keys")
@allure.title("Define report with invalid {field}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field",
    [
        "data_source",
        "report_category",
    ],
)
def test_define_report_invalid_foreign_key(
    ready_user_client,
    defined_report_by_client,
    field,
):

    with allure.step("Prepare valid report payload"):
        payload = {
            **defined_report_by_client["request_payload"],
            "report_title": generate_title("Report"),
        }

    with allure.step(f"Set non-existent ID for {field}"):
        payload[field] = INVALID_ID

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/reports",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )