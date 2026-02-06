from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    num: int
    output: str

def greeter(state: AgentState) -> AgentState:
    # It's better practice to return a dict of what changed
    return {"output": "Hi, how are you? \n"}

# This is a routing function, NOT a node
def router(state: AgentState):
    isEven = state['num'] % 2 == 0
    if isEven:
        return "even"
    else:
        return "odd"

def odd(state: AgentState) -> AgentState:
    new_output = state['output'] + 'Your given input is odd.'
    return {"output": new_output}

def even(state: AgentState) -> AgentState:
    new_output = state['output'] + 'Your given input is even.'
    return {"output": new_output}

graph = StateGraph(AgentState)

# 1. Add only the nodes that modify state
graph.add_node("greeter", greeter)
graph.add_node("odd", odd)
graph.add_node("even", even)

# 2. Define the flow
graph.add_edge(START, "greeter")

# 3. Add conditional edges directly from 'greeter' 
# This tells the graph: "After greeter finishes, run the router function to decide where to go"
graph.add_conditional_edges(
    "greeter", 
    router, 
    {
        "even": "even", 
        "odd": "odd"
    }
)

graph.add_edge('even', END)
graph.add_edge('odd', END)

app = graph.compile()

# Run the graph
response = app.invoke({'num': 2})
print(response)