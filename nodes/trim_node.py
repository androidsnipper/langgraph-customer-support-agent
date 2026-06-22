def trim_node(state):

    state["messages"] = state["messages"][-5:]

    return state