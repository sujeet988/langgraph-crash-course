import os
from typing import Annotated

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

load_dotenv()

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
    messages:Annotated[list,add_messages]

def chatbot(state: State) -> State:
    print("Calling the model...")

    response = llm.invoke(state["messages"])

    print("Response received!")

    return {"messages": [response]}

## start building the graph

builder = StateGraph(State)
## add nodes 
builder.add_node("chatbot_node",chatbot)

## add edges
builder.add_edge(START,"chatbot_node")
builder.add_edge("chatbot_node",END)

## compile the graph
graph = builder.compile()

## test
message = {
    "role": "user",
    "content": "Who walked on the moon for the first time? Print only the name"
}
# message = {"role": "user", "content": "What is the latest price of MSFT stock?"} -- this answer will not give becasue model do not haev answer

response = graph.invoke({"messages": [message]})

#print(response["messages"][-1].content)
print(response["messages"][-1].text)



