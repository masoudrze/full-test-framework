import pytest

from projects.rms.boundary_test_data import unused_single_character_title


class Client:
    def __init__(self, titles):
        self.titles = titles

    def get(self, endpoint, params):
        assert endpoint == "/items"
        offset = params["offset"]
        limit = params["limit"]
        titles = self.titles[offset:offset + limit]

        class Response:
            status_code = 200

            def json(self):
                return {"Data": {"count": len(self_titles), "results": [{"title": x} for x in titles]}}

        self_titles = self.titles
        return Response()


def test_chooses_unused_title_across_pages():
    titles = ["long title"] * 100 + list("bcdefghijklmnopqrstuvwxyz")
    assert unused_single_character_title(Client(titles), "/items", "title").casefold() == "a"


def test_skips_when_all_candidates_are_used():
    with pytest.raises(pytest.skip.Exception):
        unused_single_character_title(Client(list("abcdefghijklmnopqrstuvwxyz")), "/items", "title")
