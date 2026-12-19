import secrets
import string

import pytest


def unused_single_character_title(client, endpoint, title_field):
    titles = set()
    offset = 0
    limit = 100
    while True:
        response = client.get(endpoint, params={"limit": limit, "offset": offset})
        assert response.status_code == 200, f"Title lookup failed with HTTP {response.status_code}"
        data = response.json()["Data"]
        titles.update(item[title_field].casefold() for item in data["results"])
        offset += len(data["results"])
        if not data["results"] or offset >= data["count"]:
            break

    candidates = [char for char in string.ascii_letters if char.casefold() not in titles]
    if not candidates:
        pytest.skip("No unused single-character ASCII title is available")
    return secrets.choice(candidates)
