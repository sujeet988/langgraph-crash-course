# 5. Tool-calling agent

**Goal** — Learn how a chatbot uses tool results to decide what to do next.

**When to use it** — Use this pattern when a question needs several lookups or a final answer based on tool results.

[5_tool_call_agent.py](5_tool_call_agent.py) adds one edge to the [previous example](4_tool_call.md).

```python
builder.add_edge("tools", "chatbot")
```

The chatbot reads the results from the message history. It can request more tools or give a final answer. The graph ends when the chatbot requests no more tools.

## What does the last message show?

```python
print(state["messages"][-1].text)
```

This prints the chatbot's final answer. Using the sample prices, the expected total is **$6,004.50**.

- 20 AMZN × $150.00 = $3,000.00
- 15 MSFT × $200.30 = $3,004.50
