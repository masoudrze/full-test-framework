import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_login_with_otp(ready_user_client):

    authorization = ready_user_client.session.headers.get(
        "Authorization", ""
    )

    assert authorization.startswith("Bearer ")
    assert authorization.removeprefix("Bearer ").strip()