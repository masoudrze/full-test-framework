from core.data_generator import generate_title

import pytest


@pytest.fixture
def defined_report(authenticated_admin):

    report_title = generate_title("Report")

    payload = {
        "report_title": report_title,
        "query": (
            "SELECT USER_ID, IS_ACTIVE, FIRST_NAME, LAST_NAME, "
            "MOBILE, NATIONAL_CODE, USER_NAME, CREATED_BY, "
            "CREATED_DATE, MODIFIED_BY, MODIFIED_DATE, "
            "CREATED_USER_IP, FORCE_CHANGE_PASS "
            "FROM REPORT_MANAGEMENT_SYSTEM.RMS_USER "
            "WHERE ({IS_ACTIVE} IS NULL OR IS_ACTIVE = {IS_ACTIVE}) "
            "AND ({FIRST_NAME} IS NULL OR FIRST_NAME = {FIRST_NAME}) "
            "AND ({MOBILE} IS NULL OR MOBILE = {MOBILE}) "
            "AND ({USER_NAME} IS NULL OR USER_NAME = {USER_NAME}) "
            "AND ({CREATED_BY} IS NULL OR CREATED_BY = {CREATED_BY}) "
            "AND ({CREATED_DATE} IS NULL OR ("
            "CREATED_DATE >= TRUNC(CAST({CREATED_DATE} AS DATE)) "
            "AND CREATED_DATE < TRUNC(CAST({CREATED_DATE} AS DATE)) + 1))"
        ),
        "parameter": [
            {
                "parameter_type": "int",
                "parameter_persian_title": "IS_ACTIVE",
                "parameter_english_title": "IS_ACTIVE",
                "required": True,
            },
            {
                "parameter_type": "string",
                "parameter_persian_title": "FIRST_NAME",
                "parameter_english_title": "FIRST_NAME",
                "required": False,
            },
            {
                "parameter_type": "string",
                "parameter_persian_title": "MOBILE",
                "parameter_english_title": "MOBILE",
                "required": False,
            },
            {
                "parameter_type": "string",
                "parameter_persian_title": "USER_NAME",
                "parameter_english_title": "USER_NAME",
                "required": False,
            },
            {
                "parameter_type": "int",
                "parameter_persian_title": "CREATED_BY",
                "parameter_english_title": "CREATED_BY",
                "required": False,
            },
            {
                "parameter_type": "date",
                "parameter_persian_title": "CREATED_DATE",
                "parameter_english_title": "CREATED_DATE",
                "required": False,
            },
        ],
        "description": "دریافت افراد",
        "data_source": 1,
        "report_category": 2,
    }

    response = authenticated_admin.post(
        "/RMS/v1/reports",
        json=payload,
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return body["Data"]




@pytest.fixture
def defined_report_by_client(
    ready_user_client, defined_data_source_by_client, defined_report_category_by_client
):

    report_title = generate_title("Report")

    payload = {
        "report_title": report_title,
        "query": (
            "SELECT USER_ID, IS_ACTIVE, FIRST_NAME, LAST_NAME, "
            "MOBILE, NATIONAL_CODE, USER_NAME, CREATED_BY, "
            "CREATED_DATE, MODIFIED_BY, MODIFIED_DATE, "
            "CREATED_USER_IP, FORCE_CHANGE_PASS "
            "FROM REPORT_MANAGEMENT_SYSTEM.RMS_USER "
            "WHERE ({IS_ACTIVE} IS NULL OR IS_ACTIVE = {IS_ACTIVE}) "
            "AND ({FIRST_NAME} IS NULL OR FIRST_NAME = {FIRST_NAME}) "
            "AND ({MOBILE} IS NULL OR MOBILE = {MOBILE}) "
            "AND ({USER_NAME} IS NULL OR USER_NAME = {USER_NAME}) "
            "AND ({CREATED_BY} IS NULL OR CREATED_BY = {CREATED_BY}) "
            "AND ({CREATED_DATE} IS NULL OR ("
            "CREATED_DATE >= TRUNC(CAST({CREATED_DATE} AS DATE)) "
            "AND CREATED_DATE < TRUNC(CAST({CREATED_DATE} AS DATE)) + 1))"
        ),
        "parameter": [
            {
                "parameter_type": "int",
                "parameter_persian_title": "IS_ACTIVE",
                "parameter_english_title": "IS_ACTIVE",
                "required": True,
            },
            {
                "parameter_type": "string",
                "parameter_persian_title": "FIRST_NAME",
                "parameter_english_title": "FIRST_NAME",
                "required": False,
            },
            {
                "parameter_type": "string",
                "parameter_persian_title": "MOBILE",
                "parameter_english_title": "MOBILE",
                "required": False,
            },
            {
                "parameter_type": "string",
                "parameter_persian_title": "USER_NAME",
                "parameter_english_title": "USER_NAME",
                "required": False,
            },
            {
                "parameter_type": "int",
                "parameter_persian_title": "CREATED_BY",
                "parameter_english_title": "CREATED_BY",
                "required": False,
            },
            {
                "parameter_type": "date",
                "parameter_persian_title": "CREATED_DATE",
                "parameter_english_title": "CREATED_DATE",
                "required": False,
            },
        ],
        "description": "دریافت افراد",
        "data_source": defined_data_source_by_client["data_source_id"],
        "report_category": defined_report_category_by_client["report_category_id"],
    }

    response = ready_user_client.post(
        "/RMS/v1/reports",
        json=payload,
    )

    assert response.status_code == 201, response.text

    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    return {
    **body["Data"],
    "request_payload": payload,
}
