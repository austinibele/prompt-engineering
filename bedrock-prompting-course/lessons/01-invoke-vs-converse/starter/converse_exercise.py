"""
Module 1 — Starter exercise.

The InvokeModel call below works.  Your task: write the equivalent
Converse call that produces the same classification result.

Hints:
  - Use the converse() helper from shared.converse_helpers
  - Use user_message() to build the messages list
  - Pass the system prompt via the system= parameter
  - Use print_response() to display the result
"""

import json
from shared.bedrock_client import client, MODEL_ID
from shared.converse_helpers import converse, user_message, extract_text
from shared.pretty_print import print_response

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

SYSTEM = (
    "You are a support-ticket classifier. Respond with the single "
    "most appropriate category: billing, technical, account, or general."
)

# ── InvokeModel (already complete) ──────────────────────────────────
body = json.dumps({
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 256,
    "system": SYSTEM,
    "messages": [{"role": "user", "content": TICKET}],
})

invoke_response = client.invoke_model(modelId=MODEL_ID, body=body)
result = json.loads(invoke_response["body"].read())
print("=== InvokeModel ===")
print(result["content"][0]["text"])

# ── Converse (your turn) ────────────────────────────────────────────
# TODO: Call converse() with the same ticket and system prompt.
#       Print the response using print_response().
#       Extract and print the text using extract_text().
