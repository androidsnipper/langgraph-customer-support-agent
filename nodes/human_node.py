def hitl_node(state):

    query = state["messages"][-1].lower()

    complex_keywords = [
        "refund",
        "legal",
        "complaint",
        "escalate",
        "crash",
        "error",
        "data breach"
    ]

    if any(word in query for word in complex_keywords):

        state["needs_human"] = True
        state["awaiting_approval"] = True

        state["response"] = (
            "⚠ Human approval required before proceeding."
        )

    else:

        state["needs_human"] = False
        state["awaiting_approval"] = False

    return state