from bioagent_agent.core.state import AgentState
from bioagent_agent.models.enums import AgentStatus
from langgraph.graph import StateGraph, START, END


def validate_request(state: AgentState) -> dict:
    if not state["user_query"].strip():
        return {
            "status": AgentStatus.FAILED,
            "error": "User query cannot be empty",
            "messages": ["Request validation failed"]
        }

    return {
        "status": AgentStatus.VALIDATING,
        "error": None,
        "messages": ["Request validated successfully"]
    }

def route_after_validation(state: AgentState) -> str:
    if state["status"] == AgentStatus.COMPLETED:
        return "valid"

    return "invalid"
