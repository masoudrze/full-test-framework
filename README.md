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

### Running Framework Unit Tests

python -m pytest tests/unit -v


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

### Example Output

```json
{
    "national_code": "0000000019",
    "mobile": "09121234567",
    "user_name": "qa_a12bc345"
}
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