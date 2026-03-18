"""
Module 3 — Inference parameter comparison.

Runs the same classification prompt with four different inference
configurations so you can see how parameters affect the model's
decoding behavior — independent of the prompt content.
"""

from shared.converse_helpers import converse, user_message, extract_text
from shared.pretty_print import print_response

SYSTEM = """You are a support-ticket classifier for an e-commerce company.
Valid categories: billing, technical, account, general.
Respond with the category, then a one-sentence explanation."""

TICKET = (
    "I was charged twice for order #8471. I need a refund for the "
    "duplicate charge of $49.99 that posted on March 12."
)

MESSAGE = f"""Classify the support ticket below.

<ticket>{TICKET}</ticket>

Category:"""

CONFIGS = [
    {
        "label": "Deterministic (temp=0, maxTokens=256)",
        "inferenceConfig": {"temperature": 0.0, "maxTokens": 256},
    },
    {
        "label": "Creative (temp=1, maxTokens=256)",
        "inferenceConfig": {"temperature": 1.0, "maxTokens": 256},
    },
    {
        "label": "Truncated (temp=0, maxTokens=16)",
        "inferenceConfig": {"temperature": 0.0, "maxTokens": 16},
    },
    {
        "label": "Stop at newline (temp=0, stopSequences)",
        "inferenceConfig": {
            "temperature": 0.0,
            "maxTokens": 256,
            "stopSequences": ["\n"],
        },
    },
]

for cfg in CONFIGS:
    response = converse(
        messages=[user_message(MESSAGE)],
        system=SYSTEM,
        inference_config=cfg["inferenceConfig"],
    )
    print_response(response, label=cfg["label"])
