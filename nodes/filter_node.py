def filter_node(state):

    query = state["messages"][-1].lower()

    greetings = [
        "hi",
        "hello",
        "hey",
        "good morning"
    ]

    if query in greetings:

        state["response"] = (
            "Hello! How may I assist you today?"
        )

    return state