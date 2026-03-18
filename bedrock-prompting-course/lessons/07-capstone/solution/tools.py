"""
Mock tool implementations for the capstone.
"""

import json

MOCK_CUSTOMERS = {
    "C-1042": {
        "customer_id": "C-1042",
        "name": "Jordan Rivera",
        "tier": "gold",
        "account_since": "2022-06-15",
        "lifetime_orders": 23,
        "lifetime_spend": 1247.50,
        "open_tickets": 0,
    },
    "C-2091": {
        "customer_id": "C-2091",
        "name": "Sam Chen",
        "tier": "standard",
        "account_since": "2024-11-02",
        "lifetime_orders": 3,
        "lifetime_spend": 89.97,
        "open_tickets": 1,
    },
    "C-3500": {
        "customer_id": "C-3500",
        "name": "Alex Morgan",
        "tier": "platinum",
        "account_since": "2020-01-20",
        "lifetime_orders": 87,
        "lifetime_spend": 8432.00,
        "open_tickets": 0,
    },
}


def execute_tool(tool_name: str, tool_input: dict) -> str:
    if tool_name == "lookup_customer":
        customer = MOCK_CUSTOMERS.get(tool_input["customer_id"])
        if customer:
            return json.dumps(customer)
        return json.dumps({"error": f"Customer {tool_input['customer_id']} not found"})

    return json.dumps({"error": f"Unknown tool: {tool_name}"})
