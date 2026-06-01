from .models import AgentState


class PlannerAgent:
    async def plan(self, state: AgentState) -> str:
        return (
            f"Step 1: Analyze task '{state.task}' and split into a verified plan. "
            f"Memory recall: {bool(state.context.get('prior'))}."
        )
