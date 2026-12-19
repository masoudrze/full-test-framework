import pytest
import allure

from core.data_generator import generate_string, generate_title
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.boundary_test_data import unused_single_character_title
from projects.rms.schemas import SCHEMAS_DIR
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Report Category Boundary Testing")
@allure.title("Report category boundary - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, value_factory, expected_status",
    [
        pytest.param(
            "report_category_title",
            lambda: generate_string(0),
            400,
            id="title-min-minus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "report_category_title",
            lambda: generate_string(1),
            201,
            id="title-min",
        ),
        pytest.param(
            "report_category_title",
            lambda: generate_string(2),
            201,
            id="title-min-plus-1",
        ),
        pytest.param(
            "report_category_title",
            lambda: generate_string(99),
            201,
            id="title-max-minus-1",
        ),
        pytest.param(
            "report_category_title",
            lambda: generate_string(100),
            201,
            id="title-max",
        ),
        pytest.param(
            "report_category_title",
            lambda: generate_string(101),
            400,
            id="title-max-plus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "parent_category_id",
            lambda: -100000000000,
            400,
            id="parent-id-min-minus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "parent_category_id",
            lambda: 100000000000,
            400,
            id="parent-id-max-plus-1",
            marks=pytest.mark.negative,
        ),
        pytest.param(
            "parent_category_id",
            lambda: None,
            201,
            id="parent-id-null",
        ),
    ],
)
def test_define_report_category_boundary(
    ready_user_client,
    field,
    value_factory,
    expected_status,
):

    with allure.step("Prepare valid report category data"):
        payload = {
            "report_category_title": generate_title("Report-Category"),
            "parent_category_id": None,
        }

    with allure.step(f"Set boundary value for {field}"):
        value = value_factory()
        if field == "report_category_title" and expected_status == 201 and len(value) == 1:
            value = unused_single_character_title(ready_user_client, "/RMS/v1/report_categories", field)
        payload[field] = value

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/report_categories",
            json=payload,
        )

    if expected_status == 400:
        assert_error_response(
            response=response,
            expected_status_code=400,
            expected_result_code=400,
        )

    else:
        with allure.step("Validate successful response"):
            assert response.status_code == 201, response.text

            body = response.json()

            with allure.step("Validate created response JSON schema"):
                try:
                    assert_json_schema(body, SCHEMAS_DIR / "report_category" / "create.json")
                except ValidationError:
                    raise AssertionError("Created response does not match its JSON schema") from None

            assert body["Success"] is True
            assert body["EniacResultCode"] == 0

            data = body["Data"]

            assert data["report_category_id"] > 0
            assert data["report_category_title"] == payload["report_category_title"]
            assert data["parent_category_id"] == payload["parent_category_id"]
