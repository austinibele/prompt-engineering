"""
Module 4 — Structured output via tool schema (reliable approach).

Uses Converse's toolConfig with a forced toolChoice to guarantee
schema-conformant output.  The model returns a toolUse block whose
input matches the defined JSON schema — no parsing gymnastics.

Validates the result with Pydantic for extra safety.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from shared.converse_helpers import converse, user_message, extract_tool_use
from shared.pretty_print import print_json
from schemas import TicketClassification, CLASSIFY_TICKET_TOOL

SYSTEM = """You are a support-ticket classifier for an e-commerce company.
Classify the ticket using the classify_ticket tool."""

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

response = converse(
    messages=[user_message(f"<ticket>{TICKET}</ticket>")],
    system=SYSTEM,
    inference_config={"temperature": 0.0, "maxTokens": 256},
    tool_config={
        "tools": [CLASSIFY_TICKET_TOOL],
        "toolChoice": {"tool": {"name": "classify_ticket"}},
    },
)

tool_uses = extract_tool_use(response)
raw_input = tool_uses[0]["input"]
print_json(raw_input, label="Raw tool output")

validated = TicketClassification(**raw_input)
print(f"Validated result:")
print(f"  category: {validated.category}")
print(f"  priority: {validated.priority}")
print(f"  summary:  {validated.summary}")
