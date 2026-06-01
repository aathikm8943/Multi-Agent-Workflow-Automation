from redis.asyncio import Redis

from .memory import AgentMemory
from .planner import PlannerAgent
from .researcher import ResearcherAgent
from .executor import ExecutorAgent
from .validator import ValidatorAgent
from ..schemas.response import AgentTrace, TaskResponse
from .models import AgentState


class AgentOrchestrator:
    async def execute_task(self, task: str, redis: Redis) -> TaskResponse:
        memory = AgentMemory(redis)
        prior_context = await memory.recall_context(task)

        planner = PlannerAgent()
        researcher = ResearcherAgent()
        executor = ExecutorAgent()
        validator = ValidatorAgent()

        plan = await planner.plan(AgentState(task=task, context={"prior": prior_context}))
        research = await researcher.research(plan)
        execution = await executor.execute(research)
        validation = await validator.validate(execution)

        await memory.persist_context(task, plan)

        trace = [
            AgentTrace(agent="Planner", result=plan),
            AgentTrace(agent="Researcher", result=research),
            AgentTrace(agent="Executor", result=execution),
            AgentTrace(agent="Validator", result=validation),
        ]

        return TaskResponse(task=task, status="completed", plan=plan, trace=trace)
