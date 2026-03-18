"""
Pydantic models and Bedrock tool schemas for ticket classification.

Used by both the structured output exercise and the capstone.
"""

from pydantic import BaseModel
from typing import Literal


class TicketClassification(BaseModel):
    category: Literal["billing", "technical", "account", "general"]
    priority: Literal["high", "medium", "low"]
    summary: str


CLASSIFY_TICKET_TOOL = {
    "toolSpec": {
        "name": "classify_ticket",
        "description": "Classify and extract structured fields from a support ticket.",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": ["billing", "technical", "account", "general"],
                        "description": "Primary category of the support ticket.",
                    },
                    "priority": {
                        "type": "string",
                        "enum": ["high", "medium", "low"],
                        "description": "Urgency level based on the issue described.",
                    },
                    "summary": {
                        "type": "string",
                        "description": "One-sentence summary of the customer's issue.",
                    },
                },
                "required": ["category", "priority", "summary"],
            }
        },
    }
}
