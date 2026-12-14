class APIClientError(Exception):
    """Base exception for API client errors."""


class APITimeoutError(APIClientError):
    """Raised when a request times out."""


class APIConnectionError(APIClientError):
    """Raised when connection fails."""


class APISSLError(APIClientError):
    """Raised when SSL verification fails."""


class APIRequestError(APIClientError):
    """Raised for other request errors."""