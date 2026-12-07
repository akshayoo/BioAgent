from uuid import UUID, uuid4
from pydantic import BaseModel, Field
from ..enums import ToolStatus
from .tool_input import ToolInput
from .tool_output import ToolOutput


class ToolCall(BaseModel):
    tool_call_id: UUID = Field(default_factory=uuid4)
    tool_name: str
    status: ToolStatus
    input: ToolInput
    output: ToolOutput | None = None
    error: str | None = None
