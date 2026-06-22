import streamlit as st

from graph import graph
from database import save_conversation


# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="TechTrend Support Agent",
    page_icon="🤖"
)

st.title("🤖 TechTrend Customer Support Agent")


# -----------------------------------
# SESSION STATE
# -----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_state" not in st.session_state:
    st.session_state.pending_state = None


# -----------------------------------
# DISPLAY CHAT HISTORY
# -----------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# -----------------------------------
# USER INPUT
# -----------------------------------

prompt = st.chat_input("Enter your question...")


if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    state = {

        "user_id": "user1",

        "thread_id": "thread1",

        "messages": [prompt],

        "user_history": [],

        "needs_human": False,

        "response": "",

        "human_decision": "",

        "awaiting_approval": False
    }

    result = graph.invoke(state)

    response = result["response"]

    # -----------------------------------
    # HUMAN APPROVAL REQUIRED
    # -----------------------------------

    if result["awaiting_approval"]:

        st.session_state.pending_state = result

        st.warning(
            "⚠ Human Approval Required"
        )

        st.write(
            f"User Query: {prompt}"
        )

    else:

        save_conversation(
            "user1",
            prompt,
            response
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        with st.chat_message("assistant"):
            st.write(response)


# -----------------------------------
# HUMAN REVIEW PANEL
# -----------------------------------

if st.session_state.pending_state is not None:

    st.divider()

    st.subheader("Human Review Panel")

    pending = st.session_state.pending_state

    st.write(
        pending["messages"][-1]
    )

    col1, col2 = st.columns(2)

    # -------------------
    # APPROVE
    # -------------------

    with col1:

        if st.button("✅ Approve"):

            pending["human_decision"] = "approved"

            pending["awaiting_approval"] = False

            pending["response"] = (
                "✅ Request approved by human reviewer."
            )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": pending["response"]
                }
            )

            save_conversation(
                "user1",
                pending["messages"][-1],
                pending["response"]
            )

            st.session_state.pending_state = None

            st.rerun()

    # -------------------
    # REJECT
    # -------------------

    with col2:

        if st.button("❌ Reject"):

            pending["human_decision"] = "rejected"

            pending["awaiting_approval"] = False

            pending["response"] = (
                "❌ Request rejected by human reviewer."
            )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": pending["response"]
                }
            )

            save_conversation(
                "user1",
                pending["messages"][-1],
                pending["response"]
            )

            st.session_state.pending_state = None

            st.rerun()