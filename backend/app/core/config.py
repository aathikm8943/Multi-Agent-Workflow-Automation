from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    redis_url: str = Field("redis://redis:6379/0", env="REDIS_URL")
    langfuse_url: str = Field("http://langfuse:8000", env="LANGFUSE_URL")
    agent_namespace: str = Field("multi_agent_workflow", env="AGENT_NAMESPACE")

    class Config:
        env_file = ".env"


settings = Settings()
