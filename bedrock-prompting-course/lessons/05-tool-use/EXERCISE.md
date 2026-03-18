# Exercise 5 — Tool Use

## Goal

Implement a full tool-use loop where the model requests an order
lookup, your code provides mock data, and the model produces a
grounded response.

## Setup

```bash
export PYTHONPATH=$(pwd)
```

## Steps

### Part A — Run the tool use example

```bash
python lessons/05-tool-use/solution/tool_use.py
```

Watch the output carefully.  You'll see:
1. The initial request and the model's tool call (it asks for an order).
2. The mock tool execution and the result sent back.
3. The model's final response, grounded in real data.

### Part B — Trace the loop

Read through `tool_use.py` and `tools.py`.  Identify:
- Where the tool definitions are declared.
- Where the `stopReason` is checked.
- Where the tool is actually executed (your code, not the model).
- Where the result is sent back to the model.

### Part C — Experiment

Try modifying:
- Change the customer query to ask about a different order ID.
- Add a second tool (e.g., `check_return_eligibility`) and see if the
  model chains tool calls.
- Remove the tool config and see what happens when the model can't look
  up data.

## How to verify

The final response should:
- Reference the specific order details (items, total, date) from the
  mock data.
- Not hallucinate details that aren't in the tool result.
- Be a natural-sounding response to the customer's question.
