from uuid import UUID, uuid4
from typing import Any
from pydantic import BaseModel, Field
from .enums import AgentStatus
from .tools.tool_call import ToolCall


class AgentResponse(BaseModel):
    request_id: UUID = Field(default_factory=uuid4)
    status: AgentStatus
    message: str
    tool_calls: list[ToolCall] = Field(default_factory=list)
    requires_approval: bool = False
    result: dict[str, Any] | None = None
    error: str | None = None
