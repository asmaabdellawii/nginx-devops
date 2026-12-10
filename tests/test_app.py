from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    assert client.get("/").status_code == 200


def test_addition():
    assert client.get("/addition", params={"a": 2, "b": 3}).json()["result"] == 5


def test_divide_by_zero():
    assert client.get("/divide", params={"a": 1, "b": 0}).status_code == 400


def test_whoami(monkeypatch):
    monkeypatch.setenv("INSTANCE_ID", "apiX")
    assert client.get("/whoami").json() == {"instance": "apiX"}


def test_health():
    assert client.get("/health").json() == {"status": "ok"}
