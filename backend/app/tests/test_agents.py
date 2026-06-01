import pytest

from ..agents.service import AgentOrchestrator


@pytest.mark.asyncio
async def test_agent_pipeline_runs_successfully() -> None:
    class DummyRedis:
        def __init__(self) -> None:
            self.storage = {}

        async def get(self, key: str) -> None:
            return self.storage.get(key)

        async def set(self, key: str, value: str, ex: int | None = None) -> None:
            self.storage[key] = value

    orchestrator = AgentOrchestrator()
    response = await orchestrator.execute_task("Build an onboarding workflow", DummyRedis())

    assert response.status == "completed"
    assert response.plan.startswith("Step 1")
    assert len(response.trace) == 4
