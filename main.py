from dataclasses import dataclass

from langgraph.constants import START, END
from langgraph.graph import StateGraph

@dataclass
class State:

    value: int

def add(state: State):
    return {'value': state.value + 2}

graph = StateGraph(State)

graph.add_node('add', add)

graph.add_edge(START, 'add')
graph.add_edge('add', END)

app = graph.compile()

result = app.invoke({'value': 8})

print(result)

