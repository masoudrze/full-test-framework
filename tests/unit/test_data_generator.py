import re
from unittest.mock import patch

from core.data_generator import (
    generate_national_code,
    generate_mobile,
    generate_username,
    generate_title,
    generate_user_identity,
)


def test_generate_national_code():
    national_code = generate_national_code()

    assert isinstance(national_code, str)
    assert len(national_code) == 10
    assert national_code.isdigit()


def test_national_code_checksum():
    national_code = generate_national_code()

    total = sum(
        int(national_code[i]) * (10 - i)
        for i in range(9)
    )

    remainder = total % 11

    expected_digit = remainder if remainder < 2 else 11 - remainder

    assert int(national_code[9]) == expected_digit


def test_generate_mobile():
    mobile = generate_mobile()

    assert isinstance(mobile, str)
    assert len(mobile) == 11
    assert mobile.isdigit()
    assert mobile.startswith("0912")


def test_generate_username():
    username = generate_username()

    assert isinstance(username, str)
    assert re.fullmatch(r"qa_[a-f0-9]{8}", username)


def test_generate_title():
    title = generate_title("Report")

    assert isinstance(title, str)
    assert re.fullmatch(r"QA-Report-[a-f0-9]{8}", title)


def test_generate_title_dynamic():
    with patch("core.data_generator.uuid4") as mock_uuid:
        mock_uuid.return_value.hex = "abcdef012345"
        first_title = generate_title("Role")

        mock_uuid.return_value.hex = "12345678abcd"
        second_title = generate_title("Role")

        assert first_title == "QA-Role-abcdef01"
        assert second_title == "QA-Role-12345678"
        assert mock_uuid.call_count == 2


def test_generate_user_identity():
    identity = generate_user_identity()

    assert isinstance(identity, dict)

    assert set(identity.keys()) == {
        "national_code",
        "mobile",
        "user_name"
    }

    assert re.fullmatch(r"[0-9]{10}", identity["national_code"])
    assert re.fullmatch(r"0912[0-9]{7}", identity["mobile"])
    assert re.fullmatch(r"qa_[a-f0-9]{8}", identity["user_name"])



def test_national_code_rejects_repeated_digits():
    with patch(
        "core.data_generator.random.randint",
        side_effect=[1] * 9 + [0] * 8 + [1]
    ):
        national_code = generate_national_code()

        assert national_code == "0000000019"
        assert len(set(national_code)) > 1