"""
Module 2 — Weak prompt example.

This prompt works, but it's vague.  The model has to guess the desired
format, categories, and level of detail.  Run this a few times and
notice the inconsistency.
"""

from shared.converse_helpers import converse, user_message, extract_text
from shared.pretty_print import print_response

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

response = converse(
    messages=[user_message(f"Classify this support ticket: {TICKET}")],
    inference_config={"maxTokens": 256},
)

print_response(response, label="Weak prompt")
