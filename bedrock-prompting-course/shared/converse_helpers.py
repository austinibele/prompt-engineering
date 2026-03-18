from __future__ import annotations

"""
Helpers for building and reading Amazon Bedrock Converse API requests.

Keeps exercise code focused on the lesson topic rather than
request/response plumbing.

Usage:
    from shared.converse_helpers import converse, extract_text, extract_tool_use
"""

from shared.bedrock_client import client, MODEL_ID


def user_message(text: str) -> dict:
    """Build a single user-role message."""
    return {"role": "user", "content": [{"text": text}]}


def assistant_message(text: str) -> dict:
    """Build a single assistant-role message."""
    return {"role": "assistant", "content": [{"text": text}]}


def converse(
    messages: list[dict],
    system: str | None = None,
    model_id: str = MODEL_ID,
    inference_config: dict | None = None,
    tool_config: dict | None = None,
) -> dict:
    """
    Call Converse with sensible defaults.

    Returns the full API response dict so callers can inspect
    any field (stopReason, usage, metrics, etc.).
    """
    kwargs: dict = {
        "modelId": model_id,
        "messages": messages,
    }
    if system:
        kwargs["system"] = [{"text": system}]
    if inference_config:
        kwargs["inferenceConfig"] = inference_config
    if tool_config:
        kwargs["toolConfig"] = tool_config
    return client.converse(**kwargs)


def extract_text(response: dict) -> str:
    """Pull the first text block from a Converse response."""
    for block in response["output"]["message"]["content"]:
        if "text" in block:
            return block["text"]
    return ""


def extract_tool_use(response: dict) -> list[dict]:
    """Return all toolUse blocks from a Converse response."""
    return [
        block["toolUse"]
        for block in response["output"]["message"]["content"]
        if "toolUse" in block
    ]
