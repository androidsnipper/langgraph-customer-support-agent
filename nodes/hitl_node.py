# nodes/hitl_node.py

def hitl_node(state):
    """
    Human-In-The-Loop Node

    Decides whether a query requires
    human approval before proceeding.
    """

    query = state["messages"][-1].lower()

    # Queries requiring human approval
    complex_keywords = [
        "refund",
        "legal",
        "complaint",
        "escalate",
        "crash",
        "error",
        "data breach",
        "payment failed",
        "billing dispute",
        "account locked",
        "security issue"
    ]

    requires_human = any(
        keyword in query
        for keyword in complex_keywords
    )

    if requires_human:

        state["needs_human"] = True

        state["awaiting_approval"] = True

        state["response"] = (
            "⚠ Human approval required before proceeding."
        )

    else:

        state["needs_human"] = False

        state["awaiting_approval"] = False

        state["response"] = ""

    return state