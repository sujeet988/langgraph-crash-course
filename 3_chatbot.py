from typing import Annotated, Literal
from dotenv import load_dotenv
load_dotenv()
from typing_extensions  import TypedDict
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
import os


api_key = os.getenv("ANTHROPIC_API_KEY")
#print(f"ANTHROPIC_API_KEY: {api_key}")

#llm = init_chat_model("anthropic:claude-sonnet-4-5")
#llm = init_chat_model("openai:gpt-4o-mini")
llm = init_chat_model(
    "anthropic:claude-sonnet-4-5",
    api_key=api_key,
    temperature=0.7,
    max_tokens=1000,
    top_p=0.9,
    top_k=50,

)

class State(TypedDict):
    messages:Annotated[list,add_messages]

def chatbot(state:State) -> State:
    return {"messages":[llm.invoke(state["messages"])]}

builder = StateGraph(State)
builder.add_node("chatbot_node",chatbot)
builder.add_edge(START,"chatbot_node")
builder.add_edge("chatbot_node",END)
graph = builder.compile()

## test
message = {
    "role": "user",
    "content": "Who walked on the moon for the first time? Print only the name"
}

response = graph.invoke({"messages": [message]})

print(response["messages"][-1].content)



