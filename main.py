from langgraph.graph import StateGraph, START, END
from typing import TypedDict, List

class AgentState(TypedDict):
    name: str
    nums:List
    output:int


def greeter(state:AgentState) -> AgentState:
    state['output'] = f"Hi {state['name']},"
    return state

def operation(state:AgentState) -> AgentState:
    state['output'] += f" the sum of {state['nums']} is {sum(state['nums'])}"
    return state


graph = StateGraph(AgentState)

graph.add_node("greeter", greeter)
graph.add_node("operation", operation)

graph.add_edge(START, "greeter")
graph.add_edge("greeter", "operation")
graph.add_edge("operation", END)

app = graph.compile()


response = app.invoke({"name":"tejas", "nums":[1,2,3,4,5]})
print(response)