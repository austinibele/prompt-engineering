"""
Module 4 — Naive JSON prompting (fragile approach).

Asks the model to return JSON via prompt instructions alone.  This
often works but can break in subtle ways: markdown fences, extra text,
wrong key names, invalid JSON.

Run this a few times and compare with structured_output.py.
"""

import json
from shared.converse_helpers import converse, user_message, extract_text

SYSTEM = """You are a support-ticket classifier.
Return your answer as a JSON object with exactly these keys:
  - category (one of: billing, technical, account, general)
  - priority (one of: high, medium, low)
  - summary (one sentence describing the issue)

Return ONLY the JSON object — no explanation, no markdown fences."""

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

response = converse(
    messages=[user_message(f"<ticket>{TICKET}</ticket>")],
    system=SYSTEM,
    inference_config={"temperature": 0.0, "maxTokens": 256},
)

raw_text = extract_text(response)
print(f"Raw model output:\n{raw_text}\n")

try:
    parsed = json.loads(raw_text)
    print(f"Parsed JSON: {json.dumps(parsed, indent=2)}")
except json.JSONDecodeError as e:
    print(f"JSON parse failed: {e}")
    print("This is exactly the problem with naive JSON prompting.")
