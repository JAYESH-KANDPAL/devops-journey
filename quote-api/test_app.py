import redis

import app as quote_app


class FakeRedis:
    def __init__(self):
        self.counts = {}

    def incr(self, key):
        self.counts[key] = self.counts.get(key, 0) + 1
        return self.counts[key]


def test_health():
    client = quote_app.app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.data == b"OK"


def test_random_quote():
    client = quote_app.app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert "quote" in data
    assert "author" in data


def test_visits_increments(monkeypatch):
    fake = FakeRedis()
    monkeypatch.setattr(quote_app, "get_redis_client", lambda: fake)
    client = quote_app.app.test_client()

    first = client.get("/visits")
    second = client.get("/visits")

    assert first.status_code == 200
    assert first.get_json() == {"visits": 1}
    assert second.status_code == 200
    assert second.get_json() == {"visits": 2}


def test_visits_handles_redis_error(monkeypatch):
    def broken_client():
        raise redis.ConnectionError("connection refused")

    monkeypatch.setattr(quote_app, "get_redis_client", broken_client)
    client = quote_app.app.test_client()

    response = client.get("/visits")
    assert response.status_code == 503
    assert response.get_json()["error"] == "Redis unavailable"
