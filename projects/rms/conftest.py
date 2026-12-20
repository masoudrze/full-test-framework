import os

import pytest
from dotenv import load_dotenv


from .fixtures.auth import (
    api_client,
    authenticated_admin,
    unauthenticated_client,
)

from .fixtures.roles import (
    defined_role,
    role_with_permissions,
    defined_role_by_client,
    role_with_permissions_by_client,
)

from .fixtures.users import (
    defined_user,
    authenticate_defined_user,
    ready_user_client,
    created_user_by_client,
    independent_user_client,
    ready_user_with_report_access,
    user_without_permissions,
    user_with_limited_permissions
)

from .fixtures.categories import (
    defined_report_category,
    defined_report_category_by_client
)

from .fixtures.data_sources import (
    defined_data_source,
    defined_data_source_by_client
)

from .fixtures.reports import (
    defined_report,
    defined_report_by_client
)

from .fixtures.report_column_permission import (
    defined_report_column_permission,
    defined_report_column_permission_by_client,
)


@pytest.fixture(scope="session", autouse=True)
def reset_rms_test_data_after_session(request):
    """Reset the dedicated test database after an RMS test session."""

    load_dotenv()

    enabled = os.getenv(
        "RMS_DB_CLEANUP_ENABLED",
        "false",
    ).strip().lower()

    if enabled not in {"true", "false"}:
        raise pytest.UsageError(
            "RMS_DB_CLEANUP_ENABLED must be true or false"
        )

    if enabled == "false":
        yield
        return

    num_processes = getattr(
        request.config.option,
        "numprocesses",
        None,
    )

    if (
        request.config.pluginmanager.hasplugin("xdist")
        and num_processes not in (None, 0, "0")
    ):
        raise pytest.UsageError(
            "RMS database cleanup does not support parallel pytest workers"
        )

    required_settings = (
        "RMS_DB_USER",
        "RMS_DB_PASSWORD",
        "RMS_DB_DSN",
    )

    missing_settings = [
        name
        for name in required_settings
        if not os.getenv(name)
    ]

    if missing_settings:
        raise pytest.UsageError(
            "Missing RMS database settings: "
            + ", ".join(missing_settings)
        )

    yield

    import oracledb

    with oracledb.connect(
        user=os.environ["RMS_DB_USER"],
        password=os.environ["RMS_DB_PASSWORD"],
        dsn=os.environ["RMS_DB_DSN"],
    ) as connection:

        with connection.cursor() as cursor:
            cursor.callproc(
                "REPORT_MANAGEMENT_SYSTEM.SP_RESET_RMS_DATA"
            )

        connection.commit()

        print("\nRMS test database cleanup completed successfully.")