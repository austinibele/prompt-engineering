"""
Module 1 — Converse example.

Sends the same support-ticket classification request using the Converse
API.  The request structure is model-agnostic — swap the model ID and
the code still works.

Compare this with invoke_model_example.py to see what Converse
simplifies.
"""

from shared.bedrock_client import MODEL_ID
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

response = converse(
    messages=[user_message(TICKET)],
    system=SYSTEM,
    inference_config={"maxTokens": 256},
)

print_response(response, label="Converse response")

# Direct access to structured fields — no json.loads needed
print(f"Extracted text: {extract_text(response)}")
