import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    project: str
    environment: str
    ui_base_url: str
    api_base_url: str
    username: str
    password: str
    request_timeout: int
    otp: str


def load_settings() -> Settings:
    project = os.getenv("TEST_PROJECT", "rms")
    environment = os.getenv("TEST_ENV", "stage")

    prefix = f"{project}_{environment}".upper()

    return Settings(
        project=project,
        environment=environment,
        ui_base_url=os.getenv(f"{prefix}_UI_BASE_URL", ""),
        api_base_url=os.getenv(f"{prefix}_API_BASE_URL", ""),
        username=os.getenv(f"{prefix}_USERNAME", ""),
        password=os.getenv(f"{prefix}_PASSWORD", ""),
        otp=os.getenv(f"{prefix}_OTP", ""),
        request_timeout=int(os.getenv("REQUEST_TIMEOUT", "30")),
    )


settings = load_settings()