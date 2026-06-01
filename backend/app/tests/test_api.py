import pytest
from fastapi.testclient import TestClient

from ..core.dependencies import get_redis
from ..main import app


class DummyRedis:
    def __init__(self) -> None:
        self.storage = {}

    async def get(self, key: str) -> None:
        return self.storage.get(key)

    async def set(self, key: str, value: str, ex: int | None = None) -> None:
        self.storage[key] = value


@pytest.fixture(scope="module")
def client() -> TestClient:
    app.dependency_overrides[get_redis] = lambda: DummyRedis()
    return TestClient(app)


def test_health_check(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_task_endpoint_returns_trace(client: TestClient) -> None:
    response = client.post("/api/v1/task", json={"task": "Create a release plan"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["task"] == "Create a release plan"
    assert payload["status"] == "completed"
    assert isinstance(payload["trace"], list)
