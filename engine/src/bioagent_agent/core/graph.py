from langgraph.graph import StateGraph, START, END
from bioagent_agent.core.state import AgentState
from bioagent_agent.core.agent import validate_request
from uuid import uuid4
from bioagent_agent.models.enums import AgentStatus
from bioagent_agent.core.agent import route_after_validation


builder = StateGraph(AgentState)

builder.add_node("validate_request", validate_request)
builder.add_edge(START, "validate_request")
builder.add_edge("validate_request", END)
builder.add_conditional_edges(
    "validate_request",
    route_after_validation,
    {
        "valid": "planning",
        "invalid": END
    }
)

graph = builder.compile()

initial_state = {
    "request_id": uuid4(),
    "user_query": "Analyse my FASTQ files",
    "status": AgentStatus.COMPLETED,
    "messages": [],
    "input_files": [],
    "tool_calls": [],
    "requires_approval": False,
    "final_response": None,
    "error": None
}

result = graph.invoke(initial_state)
print(result)