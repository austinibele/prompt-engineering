from __future__ import annotations

"""
Pydantic models and Bedrock tool schemas for the capstone triage system.
"""

from pydantic import BaseModel
from typing import Literal


class TicketClassification(BaseModel):
    category: Literal["billing", "technical", "account", "general"]
    priority: Literal["high", "medium", "low"]
    summary: str
    customer_id: str


class TriageRecommendation(BaseModel):
    routing_tier: Literal["tier_1", "tier_2", "tier_3"]
    response_priority: Literal["urgent", "high", "normal", "low"]
    suggested_actions: list[str]
    internal_notes: str


CLASSIFY_TICKET_TOOL = {
    "toolSpec": {
        "name": "classify_ticket",
        "description": "Classify a support ticket and extract structured fields.",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": ["billing", "technical", "account", "general"],
                    },
                    "priority": {
                        "type": "string",
                        "enum": ["high", "medium", "low"],
                    },
                    "summary": {
                        "type": "string",
                        "description": "One-sentence summary of the issue.",
                    },
                    "customer_id": {
                        "type": "string",
                        "description": "Customer ID extracted from the ticket (e.g., C-1042).",
                    },
                },
                "required": ["category", "priority", "summary", "customer_id"],
            }
        },
    }
}

LOOKUP_CUSTOMER_TOOL = {
    "toolSpec": {
        "name": "lookup_customer",
        "description": "Look up customer information by customer ID.",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "customer_id": {
                        "type": "string",
                        "description": "The customer ID to look up.",
                    }
                },
                "required": ["customer_id"],
            }
        },
    }
}

TRIAGE_RECOMMENDATION_TOOL = {
    "toolSpec": {
        "name": "triage_recommendation",
        "description": "Produce a final triage recommendation for the support ticket.",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "routing_tier": {
                        "type": "string",
                        "enum": ["tier_1", "tier_2", "tier_3"],
                        "description": "Support tier to route the ticket to.",
                    },
                    "response_priority": {
                        "type": "string",
                        "enum": ["urgent", "high", "normal", "low"],
                    },
                    "suggested_actions": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Ordered list of actions the agent should take.",
                    },
                    "internal_notes": {
                        "type": "string",
                        "description": "Context for the assigned agent.",
                    },
                },
                "required": ["routing_tier", "response_priority", "suggested_actions", "internal_notes"],
            }
        },
    }
}
