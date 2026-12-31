# My first LangGraph workflow

In [1_simple_graph.py](1_simple_graph.py), I start with an amount in US dollars, add 8%, then convert the new total to Indian rupees. I use a fixed example rate of ₹85 per dollar.

![Workflow from START through the two calculation nodes to END](1_simple_graph.png)

## How the graph works

- **State** is the data the steps share. I use `PortfolioState`, a `TypedDict`, to describe the keys and their types.
- **Nodes** are the Python functions that do the work. I register them with `add_node()`.
- **Edges** tell LangGraph which step runs next. I connect the steps with `add_edge()`.
- **`builder.compile()`** prepares the graph to run. **`graph.invoke(...)`** runs it and returns the final state.

## Follow $100 through the graph

| Step | What happens | Value added to the state |
| --- | --- | --- |
| `START` | I provide the starting amount. | `amount_usd = 100` |
| `calc_total_node` | `calc_total` adds 8% by multiplying 100 by 1.08. | `total_usd = 108` |
| `convert_to_inr_node` | `convert_to_inr` multiplies 108 by 85. | `total_inr = 9180` |

At `END`, the state contains all three values. The second node uses the **updated total of $108**, so the extra $8 is included in the conversion.

## Why I see two results

When I run `python 1_simple_graph.py`, the script saves and opens `1_simple_graph.png`. Then it runs the same graph twice.

**First run** — I pass a fixed amount directly as a dictionary.

```python
result = graph.invoke({"amount_usd": 100000})
print(result)
```

**Second run** — I enter an amount in the terminal.

```python
amount = float(input("Enter the amount in USD: "))
input1 = PortfolioState(amount_usd=amount)
result = graph.invoke(input1)
print(result)
```

`input()` returns text, so I use `float()` to turn it into a number. Because `PortfolioState` is a `TypedDict`, calling `PortfolioState(amount_usd=amount)` creates a dictionary just like `{"amount_usd": amount}`.

If I enter `100`, the second run prints this result.

```text
{'amount_usd': 100.0, 'total_usd': 108.0, 'total_inr': 9180.0}
```
