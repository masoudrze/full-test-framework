import pytest
import allure
from core.data_generator import generate_title


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Define Report Category")
@allure.title("Define report category successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_define_report_category(ready_user_client):

    with allure.step("Prepare test data"):
        report_category_title = generate_title("Report-Category")
        parent_category_id = None

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/report_categories",
            json={"report_category_title": report_category_title,
                  "parent_category_id": parent_category_id
                  },
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 201, response.text


    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["report_category_id"], int)
        assert data["report_category_id"] > 0
        assert data["report_category_title"] == report_category_title
        assert data["parent_category_id"] == parent_category_id





@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Report Category')
@allure.story('Define Report Category With Parent')
@allure.title('Define report category with parent successfully')
@allure.severity(allure.severity_level.NORMAL)
def test_define_report_category_with_parent(ready_user_client,defined_report_category):
    with allure.step("Prepare test data"):
        parent_category_id = defined_report_category["report_category_id"]
        report_category_title = generate_title("Report-Category-with-parent")

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/report_categories",
            json={"report_category_title": report_category_title,
                  "parent_category_id": parent_category_id
                  },
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 201, response.text


    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert isinstance(data["report_category_id"], int)
        assert data["report_category_id"] > 0
        assert data["report_category_title"] == report_category_title
        assert data["parent_category_id"] == parent_category_id