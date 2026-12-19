import pytest

from projects.rms.assertions.api_assertions import assert_error_response


class FakeResponse:
    status_code = 400
    text = ""

    def __init__(self, body):
        self.body = body

    def json(self):
        return self.body


def test_error_response_accepts_documented_envelope():
    body = {"Message": "Invalid request", "EniacResultCode": 400, "Success": False, "Data": {}}
    assert assert_error_response(FakeResponse(body), 400, 400) == body


@pytest.mark.parametrize("data", [None, [], "invalid"])
def test_error_response_rejects_invalid_data_without_exposing_response(data):
    body = {"Message": "private-example", "EniacResultCode": 400, "Success": False, "Data": data}
    with pytest.raises(AssertionError) as error:
        assert_error_response(FakeResponse(body), 400, 400)
    assert "private-example" not in str(error.value)


def test_error_response_rejects_missing_message():
    body = {"EniacResultCode": 400, "Success": False, "Data": {}}
    with pytest.raises(AssertionError, match="does not match its JSON schema"):
        assert_error_response(FakeResponse(body), 400, 400)
