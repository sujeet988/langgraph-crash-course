# 4. Tool calling

**Goal** — Learn how a chatbot chooses a tool and how LangGraph runs it.

**When to use it** — Use this pattern when your app needs a raw result, such as a stock price.

In [4_tool_call.py](4_tool_call.py), the chatbot can answer directly or request one or more tool calls. After the tools run, the graph stops.

## What does the last message show?

```python
print(state["messages"][-1].text)
```

If the chatbot requests only AMZN, this prints `150.0`, the sample price of one share. Even if it requests both AMZN and MSFT, you see only the last tool result. The chatbot never gets the prices back to calculate the total.

Next, [pass the results back to the chatbot](5_tool_call_agent.md).
