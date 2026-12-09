from typing import TypedDict
from langgraph.graph import StateGraph, START,  END

class State(TypedDict):
    name: str
    greeting: str
    

def greet(state: State):
    return {"greeting": f" hello, {state['name']}"}

    
builder = StateGraph()
builder.add_node('greet', greet )
builder.add_state(START, greet)
builder.add_edge(greet, END)

graph = builder.compile()
print(graph.invoke({"name" : "parag"}))



    