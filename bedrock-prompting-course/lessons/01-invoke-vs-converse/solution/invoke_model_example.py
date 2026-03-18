"""
Module 1 — InvokeModel example.

Sends a support-ticket classification request using the lower-level
InvokeModel API.  The request body is Anthropic Claude-specific.

This is the "old way" — it works, but couples your code to the
model provider's payload schema.
"""

import json
from shared.bedrock_client import client, MODEL_ID

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

body = json.dumps({
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 256,
    "system": "You are a support-ticket classifier. Respond with the single "
              "most appropriate category: billing, technical, account, or general.",
    "messages": [
        {"role": "user", "content": TICKET},
    ],
})

response = client.invoke_model(modelId=MODEL_ID, body=body)

result = json.loads(response["body"].read())

print("=== InvokeModel response ===")
print(f"Text:       {result['content'][0]['text']}")
print(f"Stop:       {result['stop_reason']}")
print(f"In tokens:  {result['usage']['input_tokens']}")
print(f"Out tokens: {result['usage']['output_tokens']}")
