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
    data_source_ip: str
    data_source_port: str
    data_source_username: str
    data_source_password: str
    data_source_service_name: str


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
        data_source_ip=os.getenv(f"{prefix}_DATA_SOURCE_IP", ""),
        data_source_port=os.getenv(f"{prefix}_DATA_SOURCE_PORT", ""),
        data_source_username=os.getenv(f"{prefix}_DATA_SOURCE_USERNAME", ""),
        data_source_password=os.getenv(f"{prefix}_DATA_SOURCE_PASSWORD", ""),
        data_source_service_name=os.getenv(f"{prefix}_DATA_SOURCE_SERVICE_NAME", ""),
        request_timeout=int(os.getenv("REQUEST_TIMEOUT", "30")),
    )


settings = load_settings()
