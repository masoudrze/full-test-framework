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