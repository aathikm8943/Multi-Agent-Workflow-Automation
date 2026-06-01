from pydantic import BaseModel
from typing import List


class AgentTrace(BaseModel):
    agent: str
    result: str


class TaskResponse(BaseModel):
    task: str
    status: str
    plan: str
    trace: List[AgentTrace]
