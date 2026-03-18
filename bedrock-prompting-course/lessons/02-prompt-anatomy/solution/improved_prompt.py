"""
Module 2 — Improved prompt example.

Same ticket, but now with a proper system prompt, constraints,
delimiters, output instructions, and few-shot examples.  Run this
multiple times — the output should be consistent.
"""

from shared.converse_helpers import converse, user_message, extract_text
from shared.pretty_print import print_response

SYSTEM = """You are a support-ticket classifier for an e-commerce company.

Rules:
- Classify each ticket into exactly one category.
- Valid categories: billing, technical, account, general.
- Respond with ONLY the category name in lowercase.
- If a ticket could fit multiple categories, choose the primary one.
- Do not add explanation, punctuation, or extra text.

Examples:

<ticket>My password reset email never arrived.</ticket>
Category: account

<ticket>The checkout page throws a 500 error on Safari.</ticket>
Category: technical

<ticket>I was overcharged $15 on my last invoice.</ticket>
Category: billing

<ticket>Do you ship to Canada?</ticket>
Category: general"""

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

USER_MESSAGE = f"""Classify the support ticket below.

<ticket>{TICKET}</ticket>

Category:"""

response = converse(
    messages=[user_message(USER_MESSAGE)],
    system=SYSTEM,
    inference_config={"maxTokens": 32},
)

print_response(response, label="Improved prompt")
print(f"Classification: {extract_text(response).strip()}")
