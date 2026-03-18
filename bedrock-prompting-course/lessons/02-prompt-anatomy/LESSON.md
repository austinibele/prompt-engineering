# Module 2 — Prompt Anatomy and Engineering Basics

## Where this fits

In Module 1 you learned *how* to send a request to Bedrock.  Now we
focus on *what* goes inside that request — the prompt itself.

```
plain text prompt  ← you are here
  → better prompt design (structure, examples, constraints)
    → structured messages (Converse API)
```

## A prompt is more than a string

Engineers new to LLMs often treat a prompt as a single question:

> "Classify this ticket."

That works in demos but falls apart in production.  A well-designed
prompt has distinct structural components, each doing a different job.

## Anatomy of a prompt

### System prompt

Sets the model's role, constraints, and persistent instructions.
Everything in the system prompt applies to every turn in a conversation.

```
You are a support-ticket classifier for an e-commerce company.
You must classify each ticket into exactly one category.
Valid categories: billing, technical, account, general.
Respond with only the category name — no explanation.
```

### User message

The per-turn input — the actual task or question:

```
I was charged twice for order #8471 and need a refund.
```

### Constraints

Explicit boundaries on what the model should (or should not) do:

```
- Do not invent information.
- If the ticket does not fit any category, respond "general".
- Never include personally identifiable information in your response.
```

### Output instructions

Tell the model *exactly* how to format the output:

```
Respond with a single word: the category name in lowercase.
```

### Delimiters

Separate sections of input so the model doesn't confuse instructions
with data:

```
Classify the support ticket below.

<ticket>
I was charged twice for order #8471 and need a refund.
</ticket>

Category:
```

### Examples (few-shot)

Concrete input/output pairs that anchor the model's behavior:

```
<examples>
Ticket: "My password reset email never arrived."
Category: account

Ticket: "The app crashes when I open the settings page."
Category: technical

Ticket: "I was charged twice for order #8471."
Category: billing
</examples>
```

## Zero-shot vs few-shot

| Approach   | When to use |
|------------|------------|
| **Zero-shot** | The task is simple and well-described by the system prompt alone. |
| **Few-shot**  | The task has nuance, edge cases, or a specific output format that examples make clearer. |

Few-shot is not always better.  Extra examples cost tokens.  Use them
when they reduce ambiguity, not to pad the prompt.

## Why structure matters

A vague prompt gives the model maximum freedom — which means maximum
unpredictability.  Adding structure (role, constraints, format, examples)
narrows the output space toward what you actually need.

Think of it as writing a function signature: the more precise the types
and documentation, the more predictable the behavior.

## Common mistake

**Putting everything in the user message.**  Engineers often dump
role instructions, constraints, examples, and the actual query into a
single user message.  This makes it hard to iterate and impossible to
reuse the system prompt across turns.  Separate concerns: system prompt
for persistent context, user message for per-turn input.
