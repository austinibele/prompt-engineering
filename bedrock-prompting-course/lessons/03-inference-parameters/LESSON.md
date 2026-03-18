# Module 3 — Inference Parameters

## Where this fits

You've learned how to structure a request (Module 1) and how to write a
good prompt (Module 2).  Now we look at the settings that control *how
the model generates* its response — separate from *what* you asked it.

```
better prompt design
  → structured messages (Converse API)
    → controllable inference (parameters)  ← you are here
```

## Prompt content vs inference parameters

This is a critical distinction:

| Layer                | What it controls                      | Example |
|----------------------|---------------------------------------|---------|
| **Prompt content**   | What the model should do              | "Classify this ticket as billing or technical" |
| **Inference params** | How the model generates its answer    | `temperature=0` for deterministic output |

Changing inference parameters does not change the task — it changes the
model's decoding behavior.

## Key parameters in Converse

### temperature

Controls randomness.  Range: 0.0 – 1.0.

- `0.0` — Nearly deterministic.  The model picks the highest-probability
  token at each step.  Use for classification, extraction, and any task
  where consistency matters.
- `1.0` — Maximum randomness.  Use for creative tasks like brainstorming
  or generating varied examples.

### topP (nucleus sampling)

An alternative to temperature.  Instead of scaling probabilities, it
limits the token pool to the smallest set whose cumulative probability
meets `topP`.

- `topP=0.1` — Only consider the top ~10% probability mass.  Very
  focused.
- `topP=0.9` — Consider a broad range.  More variety.

In practice, adjusting temperature is usually enough.  Avoid tuning both
at the same time.

### maxTokens

Hard cap on output length.  The model stops generating once it hits this
limit, even mid-sentence.

- Too low → truncated output.
- Too high → wasted time and cost if the model rambles.

Set this based on the expected output size.  For a classification task,
`maxTokens=32` is plenty.  For a multi-paragraph summary, `256–512`.

### stopSequences

A list of strings that, when generated, cause the model to stop.  Useful
for structured output where you know the end marker.

## Common mistake

**Confusing temperature with prompt quality.**  If your classification
prompt gives inconsistent categories, the fix is usually a better prompt
(clearer constraints, examples) — not lowering the temperature.
Temperature controls output randomness, not output correctness.  Fix the
prompt first, then tune parameters.
