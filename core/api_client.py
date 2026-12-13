import time
import allure
import requests
from core.allure_reporter import (
    attach_request,
    attach_response,
    attach_error,
)



class APIClient:
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    # def request(self, method: str, endpoint: str, **kwargs):
    #     url = f"{self.base_url}/{endpoint.lstrip('/')}"
    #     kwargs.setdefault("timeout", self.timeout)

    #     return self.session.request(method, url, **kwargs)
    def request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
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

            except requests.exceptions.RequestException as error:
                attach_error(error)
                raise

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

    def set_headers(self, headers: dict):
        self.session.headers.update(headers)

    def close(self):
        self.session.close()