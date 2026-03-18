"""
Tool definitions and mock implementations for the tool-use exercise.

In a real application these functions would call databases, APIs, or
internal services.  Here they return hardcoded data so the exercise
runs without external dependencies.
"""

import json

TOOL_DEFINITIONS = [
    {
        "toolSpec": {
            "name": "lookup_order",
            "description": "Look up order details by order ID. Returns order status, items, total, and date.",
            "inputSchema": {
                "json": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order ID to look up (e.g., '8471').",
                        }
                    },
                    "required": ["order_id"],
                }
            },
        }
    },
    {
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
    },
]

MOCK_ORDERS = {
    "8471": {
        "order_id": "8471",
        "status": "delivered",
        "items": [
            {"name": "Wireless Keyboard", "qty": 1, "price": 49.99},
        ],
        "total": 49.99,
        "date": "2025-03-10",
        "customer_id": "C-1042",
    },
    "9215": {
        "order_id": "9215",
        "status": "shipped",
        "items": [
            {"name": "USB-C Hub", "qty": 1, "price": 34.99},
            {"name": "HDMI Cable", "qty": 2, "price": 12.99},
        ],
        "total": 60.97,
        "date": "2025-03-15",
        "customer_id": "C-1042",
    },
}

MOCK_CUSTOMERS = {
    "C-1042": {
        "customer_id": "C-1042",
        "name": "Jordan Rivera",
        "tier": "gold",
        "account_since": "2022-06-15",
        "orders_count": 23,
    },
}


def execute_tool(tool_name: str, tool_input: dict) -> str:
    """Dispatch a tool call to the appropriate mock function."""
    if tool_name == "lookup_order":
        order = MOCK_ORDERS.get(tool_input["order_id"])
        if order:
            return json.dumps(order)
        return json.dumps({"error": f"Order {tool_input['order_id']} not found"})

    if tool_name == "lookup_customer":
        customer = MOCK_CUSTOMERS.get(tool_input["customer_id"])
        if customer:
            return json.dumps(customer)
        return json.dumps({"error": f"Customer {tool_input['customer_id']} not found"})

    return json.dumps({"error": f"Unknown tool: {tool_name}"})
