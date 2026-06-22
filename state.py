from typing import TypedDict, List
from typing_extensions import Annotated
from operator import add


class AgentState(TypedDict):

    user_id: str

    thread_id: str

    messages: Annotated[List[str], add]

    user_history: List[dict]

    needs_human: bool

    response: str

    human_decision: str
    
    awaiting_approval: bool