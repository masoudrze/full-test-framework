import random


def generate_national_code():
    digits = [random.randint(0, 9) for _ in range(9)]

    total = sum(digit * (10 - i) for i, digit in enumerate(digits))
    remainder = total % 11

    check_digit = remainder if remainder < 2 else 11 - remainder

    return "".join(map(str, digits)) + str(check_digit)



def generate_mobile():
    return "0912" + "".join(
        str(random.randint(0, 9)) for _ in range(7)
    )