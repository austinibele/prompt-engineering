"""
Module 7 — Capstone: Support Ticket Triage System.

Two-phase flow:
  Phase 1: Classify the ticket and extract structured fields.
  Phase 2: Look up the customer, then produce a triage recommendation.

Combines: Converse API, prompt structure, inference parameters,
structured output (forced tool calls), and tool use.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from shared.converse_helpers import converse, user_message, extract_tool_use
from shared.pretty_print import print_json
from schemas import (
    TicketClassification,
    TriageRecommendation,
    CLASSIFY_TICKET_TOOL,
    LOOKUP_CUSTOMER_TOOL,
    TRIAGE_RECOMMENDATION_TOOL,
)
from tools import execute_tool
from sample_tickets import TICKETS

CLASSIFY_SYSTEM = """You are a support-ticket triage system.
Classify the ticket and extract structured fields using the classify_ticket tool.
Extract the customer ID from the ticket text if present.
If no customer ID is found, use "unknown"."""

TRIAGE_SYSTEM = """You are a support-ticket triage system.
You have the ticket classification and customer information.
Use the triage_recommendation tool to produce a routing decision.

Routing guidelines:
- tier_1: routine issues (order status, simple questions)
- tier_2: complex issues (billing disputes, technical bugs, warranty claims)
- tier_3: escalation-worthy issues (security concerns, high-value customers with urgent issues, repeated complaints)

Priority guidelines:
- urgent: security issues, platinum customers with high-priority tickets
- high: gold customers, billing disputes over $100
- normal: standard issues
- low: general inquiries"""


def classify_ticket(ticket_text: str) -> TicketClassification:
    """Phase 1: Classify and extract fields from the ticket."""
    response = converse(
        messages=[user_message(f"<ticket>{ticket_text}</ticket>")],
        system=CLASSIFY_SYSTEM,
        inference_config={"temperature": 0.0, "maxTokens": 256},
        tool_config={
            "tools": [CLASSIFY_TICKET_TOOL],
            "toolChoice": {"tool": {"name": "classify_ticket"}},
        },
    )
    tool_uses = extract_tool_use(response)
    return TicketClassification(**tool_uses[0]["input"])


def triage_ticket(ticket_text: str, classification: TicketClassification) -> TriageRecommendation:
    """Phase 2: Look up customer, then produce a triage recommendation."""
    context = (
        f"Ticket classification:\n"
        f"  Category: {classification.category}\n"
        f"  Priority: {classification.priority}\n"
        f"  Summary: {classification.summary}\n"
        f"  Customer ID: {classification.customer_id}\n\n"
        f"Original ticket:\n<ticket>{ticket_text}</ticket>\n\n"
        f"Look up the customer, then produce a triage recommendation."
    )

    messages = [user_message(context)]

    tool_config = {
        "tools": [LOOKUP_CUSTOMER_TOOL, TRIAGE_RECOMMENDATION_TOOL],
    }

    while True:
        response = converse(
            messages=messages,
            system=TRIAGE_SYSTEM,
            inference_config={"temperature": 0.0, "maxTokens": 512},
            tool_config=tool_config,
        )

        if response["stopReason"] == "tool_use":
            assistant_msg = response["output"]["message"]
            messages.append(assistant_msg)

            tool_result_content = []
            for block in assistant_msg["content"]:
                if "toolUse" not in block:
                    continue
                tu = block["toolUse"]

                if tu["name"] == "triage_recommendation":
                    return TriageRecommendation(**tu["input"])

                print(f"    → Tool call: {tu['name']}({tu['input']})")
                result = execute_tool(tu["name"], tu["input"])
                print(f"    ← Result: {result}")

                tool_result_content.append({
                    "toolResult": {
                        "toolUseId": tu["toolUseId"],
                        "content": [{"text": result}],
                    }
                })

            if tool_result_content:
                messages.append({"role": "user", "content": tool_result_content})
            continue

        break

    raise RuntimeError("Model finished without producing a triage recommendation")


def process_ticket(ticket: dict) -> None:
    print(f"\n{'#'*60}")
    print(f"  Ticket {ticket['id']}")
    print(f"{'#'*60}")
    print(f"\n  {ticket['text']}\n")

    print("  Phase 1: Classifying...")
    classification = classify_ticket(ticket["text"])
    print_json(classification.model_dump(), label="Classification")

    print("  Phase 2: Triaging...")
    recommendation = triage_ticket(ticket["text"], classification)
    print_json(recommendation.model_dump(), label="Triage Recommendation")


if __name__ == "__main__":
    for ticket in TICKETS:
        process_ticket(ticket)
