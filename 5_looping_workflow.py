from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1. Define State (adding a counter to prevent infinite loops)
class AgentState(TypedDict):
    topic: str
    joke: str
    iterations: int

# 2. Define Nodes
def generate_joke(state: AgentState):
    print(f"--- Generating Joke (Attempt {state.get('iterations', 0) + 1}) ---")
    # In a real app, call OpenAI here
    return {
        "joke": "Why did the chicken cross the road? To get to the other side.",
        "iterations": state.get("iterations", 0) + 1
    }

def critic_node(state: AgentState):
    print("--- Critic is reviewing ---")
    # Logic to decide if it's good enough
    # For this demo, we'll say it's "too short" until attempt 3
    is_good = state["iterations"] >= 3
    return {"joke": state["joke"], "is_funny": is_good}

# 3. Define the Router (The logic for the loop)
def router(state: dict):
    if state["is_funny"]:
        return "finish"  # Path A
    else:
        return "retry"   # Path B (The Loop)

# 4. Build the Graph
workflow = StateGraph(AgentState)

workflow.add_node("generator", generate_joke)
workflow.add_node("critic", critic_node)

workflow.add_edge(START, "generator")
workflow.add_edge("generator", "critic")

# Add the Loop logic
workflow.add_conditional_edges(
    "critic",         # Start from critic
    router,           # Use the router function to decide
    {
        "retry": "generator", # If router returns "retry", go back to generator
        "finish": END         # If router returns "finish", stop
    }
)

app = workflow.compile()

# Run it
response = app.invoke({"topic": "chickens", "iterations": 0})

print(response)