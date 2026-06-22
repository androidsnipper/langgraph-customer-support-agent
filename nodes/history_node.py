from database import get_history


def history_node(state):

    user_id = state["user_id"]

    history = get_history(user_id)

    state["user_history"] = history

    return state