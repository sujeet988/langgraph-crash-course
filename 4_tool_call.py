from langchain.chat_models import init_chat_model
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_core.tools  import tool
from langgraph.prebuilt import ToolNode, tools_condition
from dotenv import load_dotenv
load_dotenv()
import os


is_foundry = os.getenv("IS_FOUNDRY", "false").strip().lower() == "true"

if is_foundry:
    from langchain_azure_ai.chat_models import AzureAIOpenAIApiChatModel

    model_name = os.environ["AZURE_AI_DEPLOYMENT"]
    api_key = os.environ["AZURE_AI_API_KEY"]
    endpoint = os.environ["AZURE_AI_ENDPOINT"]

    llm = AzureAIOpenAIApiChatModel(
        model=model_name,
        endpoint=endpoint,
        credential=api_key,
    )
else:
    model_name = os.environ["MODEL_NAME"]
    provider = model_name.split(":")[0]
    key_name = "GOOGLE_API_KEY" if provider == "google_genai" else f"{provider.upper()}_API_KEY"
    api_key = os.environ[key_name]

    llm = init_chat_model(
        model=model_name,
        api_key=api_key,
        max_tokens=1000,
        timeout=30,
        max_retries=3,
    )



class State(TypedDict):
    # Messages have the type "list". The `add_messages` function
    # in the annotation defines how this state key should be updated
    # (in this case, it appends messages to the list, rather than overwriting them)
    messages:Annotated[list,add_messages]

@tool
def get_stock_price(symbol:str) -> float:
    '''Return the current price of a stock given the stock symbol
    :param symbol: stock symbol
    :return: current price of the stock
    '''
    return 
    {
        "MSFT":200.3,
        "AAPL":100.4,
        "AMZN":150.0,
        "RIL":87.6
    }.get(symbol,0.0)

tools = [get_stock_price]

llm = init_chat_model("google_genai:gemini-2.0-flash")

## bind tools
llm_with_tools = llm.bind_tools(tools)

## now create chatbot
def chatbot(state:State):
    print("Calling the model with tools...")
    response = llm.invoke(state["messages"])
    response = llm_with_tools.invoke(state["messages"])
    print("Response received!")
    return {"messages": [response]}


builder = StateGraph(State)
builder.add_node(chatbot)
builder.add_node("tools",ToolNode(tools))

## edge connections

builder.add_edge(START,"chatbot")
builder.add_conditional_edges("chatbot",tools_condition)

graph=  builder.compile()

## graph of  agent
# Save the graph beside this script and open it in Windows.
import os
from pathlib import Path
image_path = Path(__file__).with_name("4_tool_call.png")
image_path.write_bytes(graph.get_graph().draw_mermaid_png())
os.startfile(image_path)

## run test case 1
message = {
    "role": "user",
    "content": "What is the price of AAPL stock right now?"
}

state = graph.invoke({"messages":[message]})
print(state["messages"][-1].content)


