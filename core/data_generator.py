import secrets
import string
import random
from uuid import uuid4


def generate_national_code() -> str:
    while True:
        digits = [random.randint(0, 9) for _ in range(9)]

        if len(set(digits)) > 1:
            break

    total = sum(digit * (10 - i) for i, digit in enumerate(digits))

    remainder = total % 11

    check_digit = remainder if remainder < 2 else 11 - remainder

    return "".join(map(str, digits)) + str(check_digit)



def generate_mobile():
    return "0912" + "".join(
        str(random.randint(0, 9)) for _ in range(7)
    )



def generate_username() -> str:
    return f"qa_{uuid4().hex[:8]}"


def generate_title(entity: str) -> str:
    return f"QA-{entity}-{uuid4().hex[:8]}"


def generate_user_identity() -> dict[str, str]:
    return {
        "national_code": generate_national_code(),
        "mobile": generate_mobile(),
        "user_name": generate_username(),
    }


def generate_string(length: int) -> str:
    return "".join(
        secrets.choice(string.ascii_letters)
        for _ in range(length)
    )


def generate_password(length: int) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4")

    return "Aa1@" + generate_string(length - 4)