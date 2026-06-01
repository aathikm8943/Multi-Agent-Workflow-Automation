from pydantic import BaseModel
from typing import Any, Dict


class AgentState(BaseModel):
    task: str
    context: Dict[str, Any] = {}


class ToolCall(BaseModel):
    tool_name: str
    payload: Dict[str, Any] = {}
