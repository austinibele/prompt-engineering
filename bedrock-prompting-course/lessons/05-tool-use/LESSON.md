# Module 5 — Tool Use

## Where this fits

In Module 4 you used tool schemas to constrain output.  Now we use
tools for their intended purpose: **letting the model request actions
that your application executes**.

```
reliable structured results
  → tool-mediated actions  ← you are here
    → latency/cost optimization
```

## What tool use actually is

Tool use (sometimes called "function calling") is a coordination
pattern between the model and your application.  The model does **not**
execute code.  Here's what actually happens:

```
1. You send a message + tool definitions to the model.
2. The model decides it needs data and returns a toolUse block
   (tool name + input arguments).
3. Your code executes the actual function (database lookup, API call,
   calculation, etc.).
4. You send the tool result back to the model as a toolResult message.
5. The model uses the result to produce its final response.
```

The application is in control at every step.  The model is a
coordinator — it decides *what* to ask for, but your code decides
*how* (and whether) to execute it.

## The tool-use loop in Converse

### Step 1 — Define tools

```python
tool_config = {
    "tools": [{
        "toolSpec": {
            "name": "lookup_order",
            "description": "Look up an order by order ID.",
            "inputSchema": {
                "json": {
                    "type": "object",
                    "properties": {
                        "order_id": {"type": "string"}
                    },
                    "required": ["order_id"],
                }
            },
        }
    }]
}
```

### Step 2 — Send the request

```python
response = client.converse(
    modelId=MODEL_ID,
    messages=messages,
    system=[{"text": system_prompt}],
    toolConfig=tool_config,
)
```

### Step 3 — Check stopReason

If `response["stopReason"] == "tool_use"`, the model wants to call a
tool.  Extract the `toolUse` block from the response content.

### Step 4 — Execute and return results

Run your actual function, then append a `toolResult` message:

```python
messages.append(response["output"]["message"])  # assistant's tool request
messages.append({
    "role": "user",
    "content": [{
        "toolResult": {
            "toolUseId": tool_use_block["toolUseId"],
            "content": [{"text": json.dumps(result)}],
        }
    }],
})
```

### Step 5 — Call Converse again

The model now has the tool result and can produce its final answer.

## When to use tool use

| Scenario | Tool use? |
|----------|-----------|
| Model needs live data (order status, account info) | Yes |
| Model needs to perform a calculation | Yes |
| You just want structured JSON output | Use structured output (Module 4) instead |
| Model should trigger a side effect (send email, update DB) | Yes, but validate before executing |

## Common mistake

**Not looping.**  The model might request multiple tools or chain
tool calls.  Your code should loop until `stopReason` is `"end_turn"`,
not assume a single tool call.  The solution code demonstrates this
pattern.
