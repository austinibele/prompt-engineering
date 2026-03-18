# Module 8 — Guardrails

## Where this fits

```
latency/cost optimization (prompt caching)
  → production safeguards  ← you are here
```

Prompt engineering helps you get better, more consistent results from a
model.  But it is **not enough** for production safety and policy
compliance.  Guardrails add an independent control layer that works
regardless of how the prompt is written.

## What guardrails do

Amazon Bedrock Guardrails can:

- **Content filtering** — block or flag responses that contain harmful,
  inappropriate, or off-topic content.
- **Topic policies** — prevent the model from engaging with specified
  topics entirely.
- **PII handling** — detect and redact personally identifiable
  information in inputs or outputs.
- **Word/phrase filters** — block specific terms or patterns.

Guardrails are applied at the API level, sitting between the model's
output and the caller.  They act as a safety net — even a perfectly
crafted prompt can produce unexpected output, and guardrails catch what
the prompt missed.

## Why this matters

Guardrails exist because:

- Models can produce harmful or off-topic content even with good prompts.
- Compliance requirements (PII handling, content policies) need
  enforcement at the infrastructure level, not just the prompt level.
- Defense in depth: the prompt steers the model, guardrails catch what
  slips through.

The key takeaway: **prompt engineering and guardrails are complementary,
not substitutes.**  Good prompts reduce how often guardrails need to
intervene.  Guardrails ensure safety even when prompts aren't perfect.
