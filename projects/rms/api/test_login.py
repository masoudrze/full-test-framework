import pytest
from core.config import settings


@pytest.mark.api
@pytest.mark.smoke
def test_login_with_otp(authenticated_client):

    authorization = authenticated_client.session.headers.get(
        "Authorization", ""
    )

    assert authorization.startswith("Bearer ")
    assert authorization.removeprefix("Bearer ").strip()