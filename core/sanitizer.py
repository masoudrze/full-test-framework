SENSITIVE_FIELDS = {
    "authorization",
    "proxy_authorization",
    "password",
    "old_password",
    "new_password",
    "confirm_password",
    "confirm_new_password",
    "current_password",
    "access_token",
    "refresh_token",
    "token",
    "otp_string",
    "otp",
    "cookie",
    "set_cookie",
    "api_key",
    "x_api_key",
    "client_secret",
    "secret",
}


def is_sensitive_field(key):
    normalized_key = (
        str(key)
        .strip()
        .lower()
        .replace("-", "_")
    )

    return normalized_key in SENSITIVE_FIELDS


def sanitize_data(data):
    if isinstance(data, dict):
        return {
            key: "***" if is_sensitive_field(key)
            else sanitize_data(value)
            for key, value in data.items()
        }

    if isinstance(data, (list, tuple)):
        return [sanitize_data(item) for item in data]

    return data