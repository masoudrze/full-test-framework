# RMS API Test Automation

## Prerequisites

- Python 3.14
- Access to the RMS Stage API
- Access to the dedicated Oracle test database when cleanup is enabled
- Java and Allure CLI 2.x for generating HTML reports

## Setup

Create and activate a virtual environment in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create a local configuration file:

```powershell
Copy-Item .env.example .env
```

Open `.env` and fill in the required Stage API, authentication, and
data source settings. Keep this file private and do not commit it to Git.

To enable cleanup after the RMS test session, configure:

```dotenv
RMS_DB_CLEANUP_ENABLED=true
RMS_DB_USER=
RMS_DB_PASSWORD=
RMS_DB_DSN=host:port/service_name
```

Use only the dedicated test database. Cleanup is disabled by default
in `.env.example`. Avoid running multiple test sessions against the
same database at the same time.

## Run Tests

Run framework unit tests:

```powershell
python -m pytest tests/unit -v
```

Run all RMS API tests and generate an Allure report:

```powershell
python scripts/run_tests.py -s
```

View the report:

```powershell
allure open allure-report
```



### API Request and Response Reporting

All HTTP requests executed through APIClient are automatically
reported in Allure.

Each HTTP request creates an individual Allure step containing:

#### API Request
- HTTP method
- URL
- Request headers
- Query parameters
- JSON request body

#### API Response
- HTTP status code
- Response time (milliseconds)
- Response headers
- JSON response body

#### Error Reporting
- Network connection errors
- Timeout errors

#### Sensitive Data Masking
Sensitive fields are automatically masked with "***", including
passwords, authorization headers, access tokens, refresh tokens,
OTP codes, and cookies.

Masking supports nested dictionaries and lists.

#### Attachment Size Limit
JSON attachments exceeding 100 KB are replaced with a size-limit
notification to prevent excessively large Allure reports.


## Dynamic Test Data Generation

The framework provides centralized utilities for generating
dynamic test data and reducing hardcoded values.

### Available Generators

| Function | Description |
|---|---|
| generate_username() | Generates a UUID-based username |
| generate_title(entity) | Generates a dynamic entity title |
| generate_mobile() | Generates an 11-digit mobile number |
| generate_national_code() | Generates a national code with a valid checksum |
| generate_user_identity() | Generates user identity data |

### Usage

```python
from core.data_generator import (
    generate_title,
    generate_user_identity,
)

role_title = generate_title("Role")

report_title = generate_title("Report")

user_identity = generate_user_identity()
```

### Guidelines

- Use centralized generators in API tests and fixtures.
- Avoid duplicating data generation logic.
- Reuse generated values in assertions.
- Database uniqueness is not guaranteed.
- Use generated mobile numbers only with SMS delivery disabled.

### Running Unit Tests

```bash
python -m pytest tests/unit/test_data_generator.py -v
```


## Allure Report History

The framework supports automatic Allure report generation,
historical test results, trend analysis, and incremental build numbering.

### Features

- Automatic report generation after test execution
- Historical test result preservation
- Automatic build numbering
- Executor information generation
- History and duration trend charts
- Report generation for passed and failed tests
- Pytest exit code preservation
- Error handling for missing results and Allure CLI failures

Verify the Allure CLI and Java installation:

```bash
allure --version
java -version
```

### Running a Specific Test Suite

```bash
python scripts/run_tests.py projects/rms/api/Authentication
```

### Running a Specific Test

```bash
python scripts/run_tests.py projects/rms/api/Authentication/test_login.py
```

### Clearing Previous Allure Results

From the project root in PowerShell, remove previous test results while
preserving the generated report and its history:

```powershell
if (Test-Path -LiteralPath 'allure-results') {
    Remove-Item -LiteralPath 'allure-results' -Recurse -Force
}
```

To reset the generated report and its history as well, run:

```powershell
if (Test-Path -LiteralPath 'allure-report') {
    Remove-Item -LiteralPath 'allure-report' -Recurse -Force
}
```

### Report Generation Workflow

1. Execute tests using pytest.
2. Collect fresh Allure results.
3. Copy history from the previous report.
4. Calculate the next build number.
5. Generate executor.json.
6. Generate the new Allure report.

### Directory Structure

| Path | Description |
|---|---|
| scripts/run_tests.py | Test execution runner |
| scripts/generate_allure_report.py | Report and history management |
| allure-results/ | Current execution results |
| allure-report/ | Generated HTML report |
| allure-report/history/ | Historical test data |
| allure-results/executor.json | Execution metadata |

### History Management

Historical data is automatically transferred from
`allure-report/history` to `allure-results/history`
before generating a new report.

The first execution initializes the history.
Subsequent executions update the trend charts and build number.

History is stored locally and excluded from Git. CI/CD environments require
persistent storage to retain it between runs.

Do not delete the allure-report directory unless you intend
to reset the execution history.

### Running Reporting Unit Tests

```bash
python -m pytest tests/unit/test_allure_history.py tests/unit/test_run_tests.py -v --alluredir=artifacts/unit-allure-results
```

### Exit Code Handling

| Pytest Exit Code | Description | Generate Report |
|---|---|---|
| 0 | All tests passed | Yes |
| 1 | Tests failed | Yes |
| 2 | Execution interrupted | No |
| 3 | Internal error | No |
| 4 | Usage error | No |
| 5 | No tests collected | No |

If report generation fails after a successful test execution,
the runner returns exit code 1.

### Important Notes

- Use scripts/run_tests.py to automatically maintain report history.
- Direct pytest execution does not automatically generate an HTML report.
- Unit test results should be stored separately from API test results.



## API Response Schema Validation

RMS response schemas are stored as JSON files under `projects/rms/schemas/`,
grouped by API module. Shared response contracts belong in `common/`. Use
JSON Schema Draft 2020-12 and derive field types, required fields, and
nullability from the verified API contract. Keep status and business assertions
in addition to schema validation. Do not validate responses without a JSON body.

Import `SCHEMAS_DIR` from `projects.rms.schemas` and call
`core.assertions.assert_json_schema` in a descriptive Allure step. Validation
errors can contain response values; for responses that might include sensitive
data, catch `jsonschema.exceptions.ValidationError` and raise a generic
assertion with `from None`, without attaching or logging the raw response.
The RMS `assert_error_response` helper also validates the shared error envelope
against `common/error_response.json` after checking the expected status and
application result code.

Run the backend-independent validator tests with:

```powershell
python -m pytest tests/unit/test_json_schema_assertions.py
```

## Negative API Testing

The RMS API automation framework includes negative test
scenarios to validate error handling, input validation,
authentication, authorization, and data integrity.

### Test Coverage

- Invalid input validation
- Authentication and authorization
- Missing required fields
- Null value validation
- Invalid data types
- Invalid data formats
- Duplicate records
- Boundary value analysis
- Non-existent resources
- Invalid foreign keys

### Centralized Error Assertions

Negative tests use a shared assertion function located in:

`projects/rms/assertions/api_assertions.py`

The following response properties are validated:

- HTTP status code
- Success flag
- EniacResultCode

### Run Negative Tests

```powershell
python scripts/run_tests.py projects/rms/api -m negative -rs
```

### Run Full API Regression

```powershell
python scripts/run_tests.py projects/rms/api -rs
```

### Run Tests Excluding Negative Tests

```powershell
python scripts/run_tests.py projects/rms/api -m "not negative"
```

## Centralized API Client

The framework uses `APIClient` to send HTTP requests through a
centralized client.

### Example

```python
from core.api_client import APIClient

client = APIClient(
    base_url="https://example.com",
    timeout=30,
    headers={"Accept": "application/json"},
)

try:
    client.set_token("your-token")

    response = client.get("/users", params={"page": 1})

    print(response.status_code)
    print(response.json())
finally:
    client.close()
```

The client supports `GET`, `POST`, `PUT`, `PATCH`, and `DELETE`.
It also handles request timeouts and connection errors and attaches
request and response details to Allure reports.
