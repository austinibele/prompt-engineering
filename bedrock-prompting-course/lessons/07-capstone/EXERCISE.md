# Exercise 7 — Capstone: Support Ticket Triage

## Goal

Build a two-phase triage system that classifies a support ticket,
looks up the customer, and produces a structured triage recommendation.

## Setup

```bash
export PYTHONPATH=$(pwd)
```

## Steps

### Part A — Run the complete solution

```bash
python lessons/07-capstone/solution/capstone.py
```

Observe the two-phase flow:
1. **Phase 1:** The model classifies the ticket and extracts structured
   fields (category, priority, summary, customer_id).
2. **Phase 2:** The model requests a customer lookup, receives the
   result, and produces a final triage recommendation with routing
   and suggested actions.

### Part B — Build it yourself (starter)

Open `lessons/07-capstone/starter/capstone_exercise.py`.  The
scaffolding is in place — sample tickets, tool definitions, and schemas
are provided.  Fill in the TODO sections:

1. **Phase 1:** Call Converse with the classification tool and forced
   `toolChoice`.  Extract the structured result.
2. **Phase 2:** Build a new conversation with the classification
   context.  Let the model call the `lookup_customer` tool.  Handle
   the tool loop.  Force a final triage recommendation via the
   `triage_recommendation` tool.

### Part C — Try different tickets

The `sample_tickets.py` file includes several tickets.  Run the
capstone against each one and verify that:
- The category and priority make sense.
- The customer lookup returns the right data.
- The triage recommendation matches the ticket severity and customer
  tier.

## How to verify

For each ticket, the capstone should produce:
- A `TicketClassification` with valid category, priority, summary,
  and customer_id.
- A `TriageRecommendation` with routing_tier, suggested_actions (list),
  and response_priority.
- The recommendation should reflect the customer's tier (e.g., Platinum
  customers get higher routing).
