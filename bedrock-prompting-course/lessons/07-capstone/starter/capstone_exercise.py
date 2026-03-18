"""
Module 7 — Capstone starter.

The scaffolding is here: sample tickets, tool definitions, schemas, and
mock tools.  Fill in the two phases to build the triage system.

Phase 1: Classify the ticket using a forced tool call.
Phase 2: Look up the customer, then produce a triage recommendation.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "solution"))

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
    # TODO: Call converse() with:
    #   - A user message containing the ticket wrapped in <ticket> tags
    #   - system=CLASSIFY_SYSTEM
    #   - inference_config with temperature=0
    #   - tool_config with CLASSIFY_TICKET_TOOL and forced toolChoice
    #
    # Then extract the tool use block and return a TicketClassification.
    raise NotImplementedError("Implement Phase 1")


def triage_ticket(ticket_text: str, classification: TicketClassification) -> TriageRecommendation:
    """Phase 2: Look up customer, then produce a triage recommendation."""
    # TODO: Build a context message that includes the classification results
    #       and the original ticket text.
    #
    # TODO: Call converse() in a loop with LOOKUP_CUSTOMER_TOOL and
    #       TRIAGE_RECOMMENDATION_TOOL.
    #
    # TODO: When stopReason is "tool_use":
    #   - If the tool is "triage_recommendation", extract and return the result.
    #   - If the tool is "lookup_customer", call execute_tool() and send the
    #     result back.
    #
    # TODO: Return a TriageRecommendation.
    raise NotImplementedError("Implement Phase 2")


if __name__ == "__main__":
    ticket = TICKETS[0]
    print(f"\nTicket: {ticket['text']}\n")

    print("Phase 1: Classifying...")
    classification = classify_ticket(ticket["text"])
    print_json(classification.model_dump(), label="Classification")

    print("Phase 2: Triaging...")
    recommendation = triage_ticket(ticket["text"], classification)
    print_json(recommendation.model_dump(), label="Triage Recommendation")
