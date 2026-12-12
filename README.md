# Full Test Framework – RMS

## Overview

An automated testing framework for the Report Management System (RMS), designed for API testing, regression testing, and future UI test automation.

The framework uses reusable fixtures, centralized API clients, environment-based configuration, and Allure reporting.

## Technology Stack

- Python
- Pytest
- Requests
- Playwright
- Allure Report
- Python-dotenv
- JSON Schema

## Project Structure

```text
full-test-framework/
├── core/
│   ├── api_client.py
│   ├── assertions.py
│   ├── config.py
│   ├── data_generator.py
│   ├── base_page.py
│   └── logger.py
├── projects/
│   └── rms/
│       ├── api/
│       │   ├── Authentication/
│       │   ├── DataSource/
│       │   ├── ReportCategory/
│       │   ├── Role/
│       │   ├── User/
│       │   └── test_get_dashboard.py
│       ├── fixtures/
│       ├── schemas/
│       └── conftest.py
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3
- Git
- Java (for Allure CLI)
- Allure CLI
- Access to the RMS test environment

## Installation

Clone the repository:

```powershell
git clone -b RMS https://github.com/masoudrze/full-test-framework.git
cd full-test-framework
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Verify Allure installation:

```powershell
allure --version
```

## Environment Configuration

Create a `.env` file from `.env.example`:

```powershell
Copy-Item .env.example .env
```

Configure the environment variables:

```dotenv
TEST_PROJECT=rms
TEST_ENV=stage

RMS_STAGE_UI_BASE_URL=
RMS_STAGE_API_BASE_URL=

RMS_STAGE_USERNAME=
RMS_STAGE_PASSWORD=
RMS_STAGE_OTP=

REQUEST_TIMEOUT=30
```

Provide valid URLs, credentials, and the configured test OTP before running the tests.

Never commit the `.env` file or sensitive credentials to the repository.

## Running Tests

### Run all RMS tests

```powershell
python -m pytest projects/rms
```

### Run all API tests

```powershell
python -m pytest projects/rms/api
```

### Run tests for a specific module

```powershell
python -m pytest projects/rms/api/Authentication
```

### Run a specific test file

```powershell
python -m pytest projects/rms/api/User/test_get_user_detail.py
```

### Run a specific test function

```powershell
python -m pytest projects/rms/api/test_get_dashboard.py::test_get_dashboard
```

### Run tests with verbose output

```powershell
python -m pytest projects/rms -v
```

### Run tests with console output

```powershell
python -m pytest projects/rms -v -s
```

### Stop execution after the first failure

```powershell
python -m pytest projects/rms -x
```

### Rerun previously failed tests

```powershell
python -m pytest projects/rms --lf
```

### Collect tests without executing them

```powershell
python -m pytest projects/rms --collect-only
```

## Test Markers

| Marker | Description |
|---|---|
| `api` | API tests |
| `integration` | Integration tests |
| `ui` | UI tests |
| `e2e` | End-to-End tests |
| `smoke` | Smoke tests |
| `regression` | Regression tests |

Run smoke tests:

```powershell
python -m pytest projects/rms -m smoke
```

Run tests marked as regression:

```powershell
python -m pytest projects/rms -m regression
```

Run API tests excluding smoke tests:

```powershell
python -m pytest projects/rms -m "api and not smoke"
```

## Allure Reporting

Allure results are automatically generated through the configuration in `pytest.ini`.

Results directory:

```text
allure-results/
```

Previous results are automatically cleared before each test run.

### Serve Allure Report

```powershell
allure serve allure-results
```

### Generate a static report

```powershell
allure generate allure-results -o allure-report --clean
```

### Open the generated report

```powershell
allure open allure-report
```

### Allure Report Features

- Test execution summary
- Passed and failed tests
- Test execution duration
- Failure details and stack traces
- Module-based test categorization
- Test severity levels
- Test execution timeline

## Test Organization

Tests are organized using Allure decorators:

```python
@allure.epic("RMS")
@allure.feature("Dashboard")
@allure.story("Get Dashboard")
@allure.title("Get dashboard information successfully")
@allure.severity(allure.severity_level.NORMAL)
```

The hierarchy is **Epic → Feature → Story → Title**: all RMS API tests use the
`RMS` epic, a module feature (Authentication, Audit Log, Dashboard, Data Source,
Organization Reports, Permissions, Profile, Report Category, Report Column
Permissions, Report, Role, or User), an operation story, and a scenario title.
Severity is assigned per scenario according to its business impact.

### Severity Levels

| Level | Description |
|---|---|
| BLOCKER | System-wide functionality |
| CRITICAL | Critical business or security functionality |
| NORMAL | Standard functional requirements |
| MINOR | Low-impact functionality |
| TRIVIAL | Minimal-impact issues |

### Failure categories

The root `categories.json` defines ordered Allure failure categories:
Authentication Errors, Authorization Errors, Server Errors, Validation Errors,
Connection and Timeout Errors, Assertion Failures, and Unexpected Errors.
Specific message patterns take precedence over the general assertion and
unexpected-error fallbacks. These patterns classify reported failure messages;
they do not diagnose the underlying cause and an unrecognized message falls
through to a broader category.

At pytest session start the configuration is copied into the configured
`--alluredir`, after Allure initializes its results directory. This also works
when the default output directory is overridden; no copy is made if Allure
output is disabled. The default directory is cleaned for normal test runs, so
generate or serve the report after the run.

Pytest uses `--import-mode=importlib` to collect same-named test modules in
different API directories.

## Test Development Guidelines

- Use `test_` as the prefix for test files and functions.
- Use reusable fixtures for test data and authentication.
- Use the centralized `APIClient` for HTTP requests.
- Keep tests independent of execution order.
- Use isolated clients for authentication-related tests.
- Validate HTTP status codes and response data.
- Generate unique test data to prevent conflicts.
- Apply appropriate Pytest markers and Allure decorators.
- Avoid hardcoding sensitive credentials.
- Never include passwords, OTPs, or access tokens in reports.

## Supported RMS Modules

- Authentication
- User Management
- Role Management
- Data Source Management
- Report Category Management
- Dashboard

## Roadmap

- Extended API test coverage
- Negative and boundary-value testing
- Response schema validation
- Allure steps and sanitized HTTP attachments
- Test execution history
- UI automation with Playwright
- CI/CD integration

## Security

Environment files, generated reports, virtual environments, and temporary test artifacts are excluded from version control.

Run tests only against authorized test environments, as automated tests may create or modify application data.
