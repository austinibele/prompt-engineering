"""
Module 2 — Starter exercise.

The weak prompt below produces inconsistent results.  Improve it by:
  1. Adding a system prompt with role and constraints.
  2. Using <ticket> delimiters to separate data from instructions.
  3. Adding explicit output format instructions.
  4. Adding 2–3 few-shot examples.

Run your improved version multiple times and confirm the output is
stable.
"""

from shared.converse_helpers import converse, user_message, extract_text
from shared.pretty_print import print_response

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

# ── Weak version (this is what you're improving) ────────────────────
response = converse(
    messages=[user_message(f"Classify this support ticket: {TICKET}")],
    inference_config={"maxTokens": 256},
)

print_response(response, label="Weak prompt")

# ── Improved version (your turn) ────────────────────────────────────
# TODO: Define a SYSTEM prompt with role, constraints, and few-shot examples.
# TODO: Build a USER_MESSAGE with delimiters around the ticket.
# TODO: Call converse() with system=SYSTEM and a lower maxTokens.
# TODO: Print the result and confirm consistency across multiple runs.
