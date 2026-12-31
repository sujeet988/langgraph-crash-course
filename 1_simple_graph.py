import os
from pathlib import Path
from typing import TypedDict

class PortfolioState(TypedDict):
    amount_usd: float
    total_usd: float
    total_inr:float

def calc_total(state: PortfolioState) -> PortfolioState:
    '''calculating 8 percent'''
    state['total_usd'] = state['amount_usd'] * 1.08
    return state

def convert_to_inr(state: PortfolioState) -> PortfolioState:
    state['total_inr'] = state['total_usd'] * 85
    return state

from langgraph.graph import StateGraph,START,END

builder  = StateGraph(PortfolioState)
## Add Node 
builder.add_node("calc_total_node",calc_total)
builder.add_node("convert_to_inr_node",convert_to_inr)

## Add Edge 
builder.add_edge(START,"calc_total_node")
builder.add_edge("calc_total_node","convert_to_inr_node")
builder.add_edge("convert_to_inr_node",END)

## compile 
graph= builder.compile()

# Save the graph beside this script and open it in Windows.
image_path = Path(__file__).with_name("1_simple_graph.png")
image_path.write_bytes(graph.get_graph().draw_mermaid_png())
os.startfile(image_path)

## execute the code
result = graph.invoke({"amount_usd":100000})
print(result)

## another way to execute the code
amount = float(input("Enter the amount in USD: "))

input1 = PortfolioState(amount_usd=amount)

result = graph.invoke(input1)

print(result)