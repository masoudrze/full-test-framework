import pytest
from uuid import uuid4


@pytest.mark.api
def test_define_role(authenticated_client):

    title = f"QA-Role-{uuid4().hex[:8]}"

    response = authenticated_client.post(
        "/RMS/v1/roles",
        json={"title": title},
    )

    assert response.status_code == 201, response.text


    body = response.json()

    assert body["Success"] is True
    assert body["EniacResultCode"] == 0

    data = body["Data"]

    assert isinstance(data["role_id"], int)
    assert data["role_id"] > 0
    assert data["title"] == title
    assert data["is_active"] is True