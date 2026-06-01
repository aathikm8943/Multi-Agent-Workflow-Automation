from pydantic import BaseModel, Field


class TaskRequest(BaseModel):
    task: str = Field(..., example="Design a launch campaign using agents and Redis memory")
