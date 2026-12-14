import time
import allure
import requests
from typing import Any
from requests import Response
from core.allure_reporter import (
    attach_request,
    attach_response,
    attach_error,
)

from core.exceptions import (
    APITimeoutError,
    APIConnectionError,
    APISSLError,
    APIRequestError,
)



class APIClient:
    def __init__(
        self,
        base_url: str,
        timeout: int | float = 30,
        headers: dict[str, str] | None = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

        if headers:
            self.set_headers(headers)


    def _build_url(self, endpoint: str) -> str:
        return f"{self.base_url}/{endpoint.lstrip('/')}"


    def request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any,
    ) -> Response:

        method = method.upper()
        url = self._build_url(endpoint)

        kwargs.setdefault("timeout", self.timeout)

        headers = {
            **self.session.headers,
            **(kwargs.get("headers") or {})
        }

        with allure.step(f"{method.upper()} {endpoint.split('?')[0]}"):

            attach_request(
                method=method,
                url=url,
                headers=headers,
                params=kwargs.get("params"),
                body=kwargs.get("json")
            )

            start_time = time.perf_counter()

            try:
                response = self.session.request(
                    method, url, **kwargs
                )

                response_time_ms = (
                    time.perf_counter() - start_time
                ) * 1000

                attach_response(response, response_time_ms)

                return response

            except requests.exceptions.Timeout as error:
                attach_error(error)

                raise APITimeoutError(
                    f"{method} {endpoint.split('?')[0]} timed out."
                ) from error

            except requests.exceptions.SSLError as error:
                attach_error(error)

                raise APISSLError(
                    f"{method} {endpoint.split('?')[0]} SSL error."
                ) from error

            except requests.exceptions.ConnectionError as error:
                attach_error(error)

                raise APIConnectionError(
                    f"{method} {endpoint.split('?')[0]} connection failed."
                ) from error

            except requests.exceptions.RequestException as error:
                attach_error(error)

                raise APIRequestError(
                    f"{method} {endpoint.split('?')[0]} request failed."
                ) from error

    def get(self, endpoint: str, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)

    def set_headers(self, headers: dict[str, str]) -> None:
        self.session.headers.update(headers)


    def remove_header(self, key: str) -> None:
        self.session.headers.pop(key, None)


    def clear_headers(self) -> None:
        self.session.headers.clear()


    def set_token(self, token: str, scheme: str = "Bearer") -> None:
        self.set_headers({
            "Authorization": f"{scheme} {token}"
        })


    def clear_token(self) -> None:
        self.remove_header("Authorization")

    def close(self):
        self.session.close()