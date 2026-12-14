import pytest
from fastapi.testclient import TestClient

import hint_service
from load_content import read_content

BODY = {"title": "t", "instructions": "do it", "code": "print(1)"}
AUTH = {"x-internal-secret": "s"}


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("AI_SERVICE_SECRET", "s")
    return TestClient(hint_service.app)


def test_content_is_complete():
    tracks, topics = read_content()
    assert (len(tracks), len(topics)) == (8, 114)


def test_hint_requires_the_secret(client):
    assert client.post("/hint", json=BODY).status_code == 401


def test_hint_returns_model_text(client, monkeypatch):
    monkeypatch.setattr(hint_service, "ask_model", lambda request: "Try a loop.")
    assert client.post("/hint", json=BODY, headers=AUTH).json() == {"hint": "Try a loop."}


def test_missing_credentials_give_a_clear_message(client, monkeypatch, tmp_path):
    for name in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_PROFILE"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("ANTHROPIC_CONFIG_DIR", str(tmp_path))
    response = client.post("/hint", json=BODY, headers=AUTH)
    assert response.status_code == 503
    assert "credentials" in response.json()["detail"]
