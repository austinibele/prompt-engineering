# Module 6 — Prompt Caching

## Where this fits

Your prompts are well-structured, your outputs are schema-constrained,
and your tools work.  Now we optimize for **cost and latency** when the
same large context is reused across multiple requests.

```
tool-mediated actions
  → latency/cost optimization  ← you are here
    → production safeguards
```

## What prompt caching is (and isn't)

Prompt caching is **not** a prompt engineering technique.  It doesn't
make the model smarter or change the quality of its responses.

It is a **performance optimization** for scenarios where you send the
same large prefix (system prompt, reference documents, few-shot
examples) across multiple requests.  Bedrock can cache the internal
representation of that prefix so it doesn't have to reprocess it every
time.

## When it helps

- A long system prompt or policy document that every request shares.
- A large reference document (product catalog, legal terms, employee
  handbook) that multiple questions are asked against.
- A set of many few-shot examples that stays constant across queries.

The savings are in both **latency** (skip re-encoding the prefix) and
**cost** (cached input tokens are cheaper than fresh input tokens).

## How it works in Converse

You mark a **cache point** in the system prompt content.  Everything
before the cache point can be cached.

```python
response = client.converse(
    modelId=MODEL_ID,
    messages=[...],
    system=[
        {"text": large_context},
        {"cachePoint": {"type": "default"}},  # ← cache everything above
    ],
)
```

On the first call, Bedrock processes the full prefix and stores the
cached representation.  On subsequent calls with the same prefix, it
reuses the cached version.

## Reading cache metrics

The response `usage` block includes cache-related fields:

```json
{
    "inputTokens": 150,
    "outputTokens": 85,
    "cacheReadInputTokenCount": 4200,
    "cacheWriteInputTokenCount": 0
}
```

- `cacheWriteInputTokenCount > 0` — first call; the prefix was cached.
- `cacheReadInputTokenCount > 0` — subsequent call; the prefix was
  served from cache.

## Requirements and constraints

- **Minimum context size:** The cached prefix must be long enough
  (typically 1,024+ tokens for Anthropic models on Bedrock) for caching
  to activate.  Short system prompts won't trigger it.
- **Model support:** Not all models support prompt caching.  Claude
  Sonnet 4 does.
- **Cache lifetime:** Caches have a TTL (typically 5 minutes).
  Repeated requests within that window hit the cache.
- **Exact prefix match:** The cached prefix must be byte-identical.
  Any change to the cached portion invalidates it.

## Common mistake

**Assuming caching is always beneficial.**  If your system prompt is
short (under 1,024 tokens) or every request has a different prefix,
caching won't activate or won't help.  It's specifically for repeated,
large, stable prefixes.
