# Module 7 — Capstone: Support Ticket Triage System

## Where this fits

This is the final hands-on module.  You'll combine everything from the
course into a single working application.

```
plain text prompt → better prompt design → structured messages
  → controllable inference → reliable structured results
    → tool-mediated actions → capstone  ← you are here
```

## The scenario

Build a **support ticket triage system** that:

1. Receives a raw support ticket (plain text).
2. Classifies the ticket and extracts structured fields using a
   schema-constrained tool call.
3. Looks up the customer's account information using a tool call.
4. Produces a final triage recommendation as structured output.

## What you're combining

| Module | How it's used in the capstone |
|--------|-------------------------------|
| 1 — Converse | All calls use the Converse API |
| 2 — Prompt anatomy | System prompt with role, constraints, delimiters |
| 3 — Inference params | temperature=0 for deterministic classification |
| 4 — Structured output | Forced tool calls to guarantee schema-conformant JSON |
| 5 — Tool use | Customer lookup tool with a full request/execute/return loop |

## The two-phase flow

### Phase 1 — Classify and extract

Send the ticket to the model with a classification tool.  The model
returns structured fields: category, priority, summary, and
customer_id (extracted from the ticket text).

### Phase 2 — Enrich and recommend

Take the customer_id from Phase 1, look up the customer's tier and
order history via a tool call, then ask the model to produce a final
triage recommendation that accounts for both the ticket content and
the customer context.

## Why two phases?

Splitting the work into two calls makes each step testable and
debuggable independently.  The first call is pure extraction (no tool
execution needed).  The second call involves tool coordination.  This
mirrors how real production systems chain model calls with
application logic between them.

## Common mistake

**Trying to do everything in one call.**  It's tempting to define all
tools and schemas upfront and let the model figure out the flow.  This
works for simple cases but becomes hard to debug and unreliable for
multi-step workflows.  Break it into explicit phases with clear
inputs and outputs.
