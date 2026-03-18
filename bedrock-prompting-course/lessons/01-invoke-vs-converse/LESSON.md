# Module 1 — InvokeModel vs Converse

## Where this fits

This is the starting point of the course.  Before you write better
prompts, you need to understand the two main ways to send a prompt to a
model through Amazon Bedrock's runtime API.

## The two inference paths

### InvokeModel (the original path)

`InvokeModel` is Bedrock's first-generation inference operation.  You
pass a **model-specific** JSON body — the shape depends on which
foundation model you're calling.  For Anthropic Claude, the body
contains `anthropic_version`, `messages`, `max_tokens`, etc.  For Amazon
Titan it would be a completely different schema.

```python
response = client.invoke_model(
    modelId="us.anthropic.claude-sonnet-4-20250514",
    body=json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 256,
        "messages": [{"role": "user", "content": "Classify this ticket..."}],
    }),
)
```

This works, but it has practical downsides:

- You must know the exact payload schema for each model provider.
- Switching models means rewriting the request body.
- Features like tool use and system prompts are wired differently per
  provider.

### Converse (the unified path)

AWS introduced the **Converse** API to fix these problems.  Converse
uses a single request structure that works across all supported models:

```python
response = client.converse(
    modelId="us.anthropic.claude-sonnet-4-20250514",
    messages=[{"role": "user", "content": [{"text": "Classify this ticket..."}]}],
    inferenceConfig={"maxTokens": 256},
)
```

The same code works if you swap the model ID to a different supported
model — no payload changes required.

### What Converse standardises

| Concern              | InvokeModel                         | Converse                     |
|----------------------|-------------------------------------|------------------------------|
| Message format       | Model-specific                      | Unified `messages` list      |
| System prompt        | Provider-specific field             | Top-level `system` parameter |
| Inference config     | Embedded in model body              | `inferenceConfig` object     |
| Tool use             | Provider-specific                   | `toolConfig` object          |
| Structured output    | Provider-specific                   | Supported natively           |
| Response parsing     | `json.loads(response["body"].read())`| Direct dict access           |

## Why Converse exists

Bedrock hosts models from multiple providers (Anthropic, Meta, Amazon,
Mistral, Cohere, and others).  Early users had to learn each provider's
JSON format and rewrite code when switching models.  Converse is the
application-facing abstraction that makes model choice an infrastructure
decision, not a code change.

## When to use each

| Use case | Recommendation |
|----------|---------------|
| New application code | **Converse** — always prefer this |
| Existing InvokeModel code that works | Keep it, migrate when convenient |
| Accessing a model feature not yet surfaced in Converse | InvokeModel as a fallback |

## Common mistake

**Mixing up the body format.**  A common early error is passing an
InvokeModel-style body to Converse or vice versa.  Converse does not
take a raw JSON `body` — it takes structured keyword arguments
(`messages`, `system`, `inferenceConfig`, etc.).  InvokeModel takes a
single opaque `body` bytes field that you must serialize yourself.
