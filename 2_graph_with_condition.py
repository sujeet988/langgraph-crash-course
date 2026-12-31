from typing import TypedDict,Literal

class PortfolioState(TypedDict):
    amount_usd: float
    total_usd: float
    target_currency: Literal["INR","EUR"]
    total:float

def calc_total(state:PortfolioState) -> PortfolioState:
    state['total_usd'] = state['amount_usd'] * 1.8
    return state

def convert_to_inr(state:PortfolioState) -> PortfolioState:
    state['total']= state['amount_usd'] * 85
    return state

def convert_to_eur(state: PortfolioState) -> PortfolioState:
    state['total'] = state['total_usd'] * 0.9
    return state
def choose_conversion(state:PortfolioState) -> str:
    return state['target_currency']

from langgraph.graph import StateGraph,START,END

builder = StateGraph(PortfolioState)

## Add node
builder.add_node("calc_total_node",calc_total)
builder.add_node("convert_to_inr_node",convert_to_inr)
builder.add_node("convert_to_eur_node", convert_to_eur)


## build Add Edge
builder.add_edge(START,"calc_total_node")
builder.add_conditional_edges("calc_total_node",
    choose_conversion,
    {
        "INR":"convert_to_inr_node",
        "EUR":"convert_to_eur_node"
    }
)
#builder.add_edge(["convert_to_inr_node","convert_to_eur_node"],END)
builder.add_edge("convert_to_inr_node",END)
builder.add_edge("convert_to_eur_node",END)
graph = builder.compile()

# Save the graph beside this script and open it in Windows.
import os
from pathlib import Path
image_path = Path(__file__).with_name("2_graph_with_condition.png")
image_path.write_bytes(graph.get_graph().draw_mermaid_png())
os.startfile(image_path)

## test and run

inputdata = PortfolioState(amount_usd=5000,target_currency="EUR")
result = graph.invoke(inputdata)
print(result)