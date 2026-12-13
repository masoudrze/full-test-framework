import json
import allure

from core.sanitizer import sanitize_data


# def attach_json(name, data):
#     sanitized_data = sanitize_data(data)

#     allure.attach(
#         body=json.dumps(
#             sanitized_data,
#             indent=4,
#             ensure_ascii=False,
#             default=str
#         ),
#         name=name,
#         attachment_type=allure.attachment_type.JSON
#     )

MAX_ATTACHMENT_SIZE = 100 * 1024  # 100 KB


def attach_json(name, data):
    sanitized_data = sanitize_data(data)

    content = json.dumps(
        sanitized_data,
        indent=4,
        ensure_ascii=False,
        default=str
    )

    size = len(content.encode("utf-8"))

    if size > MAX_ATTACHMENT_SIZE:
        content = json.dumps(
            {
                "message": "Attachment exceeded size limit",
                "original_size_bytes": size,
                "max_size_bytes": MAX_ATTACHMENT_SIZE,
                "body": "[Content omitted]"
            },
            indent=4
        )

    allure.attach(
        body=content,
        name=name,
        attachment_type=allure.attachment_type.JSON
    )





def attach_request(method, url, headers=None, params=None, body=None):
    request_data = {
        "method": method.upper(),
        "url": url.split("?")[0],
        "headers": dict(headers or {}),
        "query_params": params or {},
        "body": body
    }

    attach_json("API Request", request_data)


def attach_response(response, response_time_ms):
    try:
        response_body = response.json()
    except ValueError:
        response_body = (
            "[Non-JSON content omitted]"
            if response.content else None
        )

    response_data = {
        "status_code": response.status_code,
        "response_time_ms": round(response_time_ms, 2),
        "headers": dict(response.headers),
        "body": response_body
    }

    attach_json("API Response", response_data)


def attach_error(error):
    allure.attach(
        body=type(error).__name__,
        name="API Error",
        attachment_type=allure.attachment_type.TEXT
    )