# Module 4 — Structured Output

## Where this fits

You can now write good prompts and control inference behavior.  But in
production, you don't just need *text* — you need **reliable,
machine-parseable data** that downstream systems can consume.

```
controllable inference (parameters)
  → reliable structured results  ← you are here
    → tool-mediated actions
```

## The problem with naive JSON prompting

The simplest approach is to ask the model to return JSON:

```
Return your answer as JSON with keys: category, priority, summary.
```

This often works, but it's fragile:

- The model may wrap the JSON in markdown fences (` ```json ... ``` `).
- It may add explanatory text before or after the JSON.
- It may use slightly different key names or add extra fields.
- It may produce invalid JSON (unclosed braces, trailing commas).

Your code downstream does `json.loads()` on the output and gets an
exception at 2 AM.

## Structured output via tool use

Bedrock's Converse API supports structured output by leveraging the tool
use mechanism.  You define a "tool" whose input schema is the JSON
structure you want, and the model is forced to produce a conformant
response.

The key insight: you're not actually calling a tool.  You're using the
tool schema as a **contract** that constrains the model's output.

```python
tool_config = {
    "tools": [{
        "toolSpec": {
            "name": "classify_ticket",
            "description": "Classify a support ticket.",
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
                    },
                    "required": ["category", "priority", "summary"],
                }
            },
        }
    }],
    "toolChoice": {"tool": {"name": "classify_ticket"}},
}
```

When `toolChoice` forces a specific tool, the model *must* return a
`toolUse` block whose `input` conforms to that schema.  Your code reads
the structured input directly — no `json.loads` on free text.

## Why this matters for engineers

| Concern            | Naive JSON prompt | Structured output |
|--------------------|-------------------|-------------------|
| Schema conformance | Best-effort       | Enforced          |
| Parsing reliability| Fragile           | Guaranteed structure |
| Downstream safety  | Needs validation  | Schema is the validation |
| Key/field naming   | May drift         | Locked by schema  |

## Pydantic for additional validation

Even with structured output, you may want runtime type checking —
especially for enum values or business rules the schema can't express.
Pydantic models let you validate the tool output in one line:

```python
from pydantic import BaseModel

class TicketClassification(BaseModel):
    category: str
    priority: str
    summary: str

result = TicketClassification(**tool_use_block["input"])
```

## Common mistake

**Forgetting `toolChoice`.**  If you define the tool but don't set
`toolChoice`, the model may choose to respond with plain text instead
of a tool call.  Always set `toolChoice` to force the structured
response when you need guaranteed schema output.
