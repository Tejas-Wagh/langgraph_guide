from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from dotenv import load_dotenv
from openai import OpenAI 

load_dotenv()

client = OpenAI()



class AgentState(TypedDict):
    topic:str
    joke:str
    poem:str
    fun_facts:str


def getJoke(state:AgentState) -> AgentState:
    response = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[{
            'role':'user',
            'content':f'Give me joke on ${state['topic']}'
        }]
    )

    return {'joke' : response.choices[0].message.content}


def getFunFacts(state:AgentState) -> AgentState:
    response = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[{
            'role':'user',
            'content':f'Give me fun facts on ${state['topic']}'
        }]
    )

    return {'fun_facts' : response.choices[0].message.content}


def getPoem(state:AgentState) -> AgentState:
    response = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[{
            'role':'user',
            'content':f'Give me poem on ${state['topic']}'
        }]
    )

    return {'poem' : response.choices[0].message.content}


graph = StateGraph(AgentState)

graph.add_node("getJoke", getJoke)
graph.add_node("getFunFacts", getFunFacts)
graph.add_node("getPoem", getPoem)

graph.add_edge(START, "getJoke")
graph.add_edge(START, "getFunFacts")
graph.add_edge(START, "getPoem")

graph.add_edge("getJoke", END)
graph.add_edge("getFunFacts", END)
graph.add_edge("getPoem", END)

app = graph.compile()

final_state = app.invoke({'topic':'cricket'})

# display(Image(app.get_graph().draw_mermaid_png()))

print("--- JOKE ---")
print(final_state.get('joke'))
print("\n--- FUN FACTS ---")
print(final_state.get('fun_facts'))
print("\n--- POEM ---")
print(final_state.get('poem'))




