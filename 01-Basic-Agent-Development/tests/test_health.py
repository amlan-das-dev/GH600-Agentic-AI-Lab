import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_returns_expected_response():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "application": "GH600 Agentic AI Lab",
    }


def test_version_returns_expected_response():
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {
        "application": "GH600 Agentic AI Lab",
        "version": "1.0",
    }


@pytest.mark.parametrize("path", ["/docs", "/redoc", "/openapi.json", "/missing"])
def test_other_paths_are_not_exposed(path):
    assert client.get(path).status_code == 404
