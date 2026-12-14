from typing import TypedDict, Annotated, List
from operator import add
from pathlib import Path
from uuid import UUID
from bioagent_agent.models.enums import AgentStatus
from bioagent_agent.models.tools.tool_call import ToolCall


class AgentState(TypedDict):
    request_id : UUID
    user_query : str
    status : AgentStatus
    messages : Annotated[list[str], add]
    input_files: list[Path]
    tool_calls : Annotated[list[ToolCall], add]
    requires_approval: bool
    final_response: str | None
    error: str | None


