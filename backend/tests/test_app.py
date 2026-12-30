import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.app.main import create_app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("DEEPSHIELD_LOG_LEVEL", "INFO")
    with TestClient(create_app()) as session:
        yield session


def test_startup(client):
    assert client.app.title == "DeepShield AI"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_info(client):
    response = client.get("/api/v1/info")
    assert response.status_code == 200
    assert response.json() == {
        "name": "DeepShield AI",
        "agents": "not_implemented",
        "detection": "not_implemented",
    }


def test_invalid_config(monkeypatch):
    monkeypatch.setenv("DEEPSHIELD_LOG_LEVEL", "invalid")
    with pytest.raises(ValidationError, match="log_level"):
        create_app()


def test_missing(client):
    response = client.get("/unknown")
    assert response.status_code == 404
    assert response.json() == {"error": "Not Found"}


def test_method(client):
    response = client.post("/health")
    assert response.status_code == 405
    assert set(response.headers["allow"].split(", ")) == {"GET", "HEAD"}
    assert client.head("/health").content == b""
    assert response.json() == {"error": "Method Not Allowed"}


def test_errors_redacted(client):
    @client.app.get("/probe")
    def probe(value: int):
        raise RuntimeError("private")

    invalid = client.get("/probe?value=private")
    assert invalid.status_code == 422
    assert invalid.json() == {"error": "Unprocessable Entity"}
    assert "private" not in invalid.text
    response = client.get("/probe?value=1")
    assert response.status_code == 500
    assert response.json() == {"error": "Internal Server Error"}


def test_log_fields(client, caplog):
    import json

    from backend.app.main import logger

    logger.addHandler(caplog.handler)
    try:
        client.get("/private?name=private")
    finally:
        logger.removeHandler(caplog.handler)
    events = [json.loads(r.message) for r in caplog.records if r.name == logger.name]
    assert events == [{"event": "request", "status": 404}]


def test_app_log_levels_are_independent(monkeypatch, caplog):
    from backend.app.main import logger

    monkeypatch.delenv("DEEPSHIELD_LOG_LEVEL", raising=False)
    default_app = create_app()
    monkeypatch.setenv("DEEPSHIELD_LOG_LEVEL", "WARNING")
    warning_app = create_app()
    logger.addHandler(caplog.handler)
    try:
        with TestClient(default_app) as normal, TestClient(warning_app) as quiet:
            normal.get("/health")
            quiet.get("/health")
            quiet.get("/unknown")
    finally:
        logger.removeHandler(caplog.handler)
    assert [r.levelname for r in caplog.records if r.name == logger.name] == [
        "INFO",
        "WARNING",
    ]


@pytest.mark.parametrize("path", ["/api/v1/detect", "/api/v1/agents", "/upload"])
def test_unavailable_routes(client, path):
    assert client.post(path).status_code == 404


@pytest.mark.parametrize("path", ["/health", "/api/v1/info"])
def test_head(client, path):
    response = client.head(path)
    assert response.status_code == 200
    assert response.content == b""
