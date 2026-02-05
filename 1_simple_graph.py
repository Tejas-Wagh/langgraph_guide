from langgraph.graph import StateGraph, START, END
from typing import TypedDict, List

class AgentState(TypedDict):
    message:str


def greeter(state:AgentState) -> AgentState:
    state['message'] = f"Hi {state['message']},"
    return state

graph = StateGraph(AgentState)

graph.add_node("greeter", greeter)

graph.add_edge(START, "greeter")
graph.add_edge("greeter", END)

app = graph.compile()


response = app.invoke({"message":"John"})
print(response)