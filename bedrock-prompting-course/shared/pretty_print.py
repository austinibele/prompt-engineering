from __future__ import annotations

"""
Pretty-print helpers for Bedrock Converse responses.

Makes exercise output readable in the terminal without
cluttering exercise code with formatting logic.

Usage:
    from shared.pretty_print import print_response, print_tool_calls, print_json
"""

import json


def print_response(response: dict, label: str = "Response") -> None:
    """Print text content, stop reason, and token usage from a Converse response."""
    print(f"\n{'='*60}")
    print(f"  {label}")
    print(f"{'='*60}")

    for block in response["output"]["message"]["content"]:
        if "text" in block:
            print(f"\n{block['text']}")
        elif "toolUse" in block:
            tu = block["toolUse"]
            print(f"\n[Tool call: {tu['name']}]")
            print(json.dumps(tu["input"], indent=2))

    stop = response.get("stopReason", "unknown")
    usage = response.get("usage", {})
    print(f"\n--- stop: {stop} | "
          f"in: {usage.get('inputTokens', '?')} | "
          f"out: {usage.get('outputTokens', '?')} ---\n")


def print_tool_calls(tool_uses: list[dict]) -> None:
    """Print a list of tool-use blocks."""
    for tu in tool_uses:
        print(f"\n  Tool: {tu['name']}")
        print(f"  ID:   {tu['toolUseId']}")
        print(f"  Input: {json.dumps(tu['input'], indent=4)}")


def print_json(data, label: str = "JSON") -> None:
    """Pretty-print any JSON-serialisable object."""
    print(f"\n{'='*60}")
    print(f"  {label}")
    print(f"{'='*60}")
    print(json.dumps(data, indent=2, default=str))
    print()
