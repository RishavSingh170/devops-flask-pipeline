from datetime import datetime
from app.main import app


def test_index():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert b"running" in res.data


def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_time():
    client = app.test_client()
    res = client.get("/time")
    assert res.status_code == 200
    data = res.get_json()
    assert "utc_time" in data
    # Validate ISO-8601 timestamp format
    datetime.fromisoformat(data["utc_time"])
