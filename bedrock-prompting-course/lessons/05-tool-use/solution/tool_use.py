"""
Module 5 — Tool use with a complete request/execute/return loop.

Demonstrates the full tool-use pattern:
  1. Send a user query with tool definitions.
  2. Model returns a toolUse request (it wants to look up an order).
  3. Application executes the tool and returns the result.
  4. Model produces a final response grounded in the tool data.

The loop handles multiple sequential tool calls — the model may ask
for more than one lookup before producing a final answer.
"""

from shared.converse_helpers import converse, user_message, extract_text
from shared.pretty_print import print_response, print_tool_calls
from tools import TOOL_DEFINITIONS, execute_tool

SYSTEM = """You are a helpful customer-support agent for an e-commerce company.
You have access to tools that can look up order and customer information.
Always use the tools to get real data — never make up order details.
After gathering the information you need, respond to the customer clearly
and concisely."""

CUSTOMER_QUERY = (
    "Hi, I was charged twice for order #8471. Can you look into this "
    "and help me get a refund for the duplicate charge?"
)

tool_config = {"tools": TOOL_DEFINITIONS}
messages = [user_message(CUSTOMER_QUERY)]

print(f"Customer: {CUSTOMER_QUERY}\n")

while True:
    response = converse(
        messages=messages,
        system=SYSTEM,
        inference_config={"temperature": 0.0, "maxTokens": 512},
        tool_config=tool_config,
    )

    if response["stopReason"] == "tool_use":
        assistant_msg = response["output"]["message"]
        messages.append(assistant_msg)

        tool_result_content = []
        for block in assistant_msg["content"]:
            if "toolUse" not in block:
                continue
            tu = block["toolUse"]
            print(f"  → Model requests tool: {tu['name']}({tu['input']})")

            result = execute_tool(tu["name"], tu["input"])
            print(f"  ← Tool result: {result}\n")

            tool_result_content.append({
                "toolResult": {
                    "toolUseId": tu["toolUseId"],
                    "content": [{"text": result}],
                }
            })

        messages.append({"role": "user", "content": tool_result_content})
        continue

    # stopReason == "end_turn" — model is done
    print_response(response, label="Final response to customer")
    break
