from langgraph.graph import StateGraph, END

from state import AgentState

from nodes.history_node import history_node
from nodes.trim_node import trim_node
from nodes.hitl_node import hitl_node
from nodes.llm_node import llm_node


def route_after_hitl(state):

    if state["needs_human"]:
        return "human"

    return "llm"


builder = StateGraph(AgentState)

builder.add_node("history", history_node)
builder.add_node("trim", trim_node)
builder.add_node("hitl", hitl_node)
builder.add_node("llm", llm_node)

builder.set_entry_point("history")

builder.add_edge("history", "trim")
builder.add_edge("trim", "hitl")

builder.add_conditional_edges(
    "hitl",
    route_after_hitl,
    {
        "llm": "llm",
        "human": END
    }
)

builder.add_edge("llm", END)

graph = builder.compile()