
from pydantic import BaseModel, Field


class ToolRequest(BaseModel):
    caller_id: str
    role: str
    args: dict = Field(default_factory=dict)
