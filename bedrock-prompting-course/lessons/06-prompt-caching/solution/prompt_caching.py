"""
Module 6 — Prompt caching demonstration.

Loads a large company policy document as the system prompt context,
places a cache point after it, then sends three different questions
against the same context.

Observe:
  - Call 1: cacheWriteInputTokenCount > 0 (prefix is cached)
  - Calls 2–3: cacheReadInputTokenCount > 0 (prefix served from cache)
  - Latency should decrease for calls 2–3
"""

import time
from pathlib import Path

from shared.bedrock_client import client, MODEL_ID
from shared.converse_helpers import user_message, extract_text

POLICY_FILE = Path(__file__).parent / "large_context.txt"
POLICY_TEXT = POLICY_FILE.read_text()

SYSTEM_WITH_CACHE = [
    {"text": f"You are a support agent. Answer questions using ONLY the policy below.\n\n{POLICY_TEXT}"},
    {"cachePoint": {"type": "default"}},
]

QUESTIONS = [
    "What is the return window for electronics?",
    "When should an agent escalate a refund to Tier 3?",
    "What are the shipping options for Gold-tier customers?",
]


def ask(question: str, call_number: int) -> None:
    start = time.time()
    response = client.converse(
        modelId=MODEL_ID,
        messages=[user_message(question)],
        system=SYSTEM_WITH_CACHE,
        inferenceConfig={"temperature": 0.0, "maxTokens": 256},
    )
    elapsed_ms = (time.time() - start) * 1000

    usage = response.get("usage", {})
    answer = extract_text(response)

    print(f"\n{'='*60}")
    print(f"  Call {call_number}: {question}")
    print(f"{'='*60}")
    print(f"\n{answer}\n")
    print(f"  latency:     {elapsed_ms:.0f} ms")
    print(f"  inputTokens: {usage.get('inputTokens', '?')}")
    print(f"  outputTokens: {usage.get('outputTokens', '?')}")
    print(f"  cacheWrite:  {usage.get('cacheWriteInputTokenCount', 0)}")
    print(f"  cacheRead:   {usage.get('cacheReadInputTokenCount', 0)}")
    print()


for i, q in enumerate(QUESTIONS, 1):
    ask(q, i)
