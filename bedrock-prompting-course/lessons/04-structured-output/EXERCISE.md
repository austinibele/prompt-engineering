# Exercise 4 — Structured Output

## Goal

Compare naive JSON prompting (fragile) with schema-constrained
structured output (reliable), then validate the result with Pydantic.

## Setup

```bash
export PYTHONPATH=$(pwd)
```

## Steps

### Part A — Naive JSON prompting

```bash
python lessons/04-structured-output/solution/naive_json.py
```

Run it 3–4 times.  Watch for:
- Does the model always return valid JSON?
- Does it sometimes wrap the JSON in markdown fences?
- Does it add extra text before or after the JSON?
- Are the keys exactly what you asked for?

### Part B — Structured output via tool schema

```bash
python lessons/04-structured-output/solution/structured_output.py
```

Run it 3–4 times.  Notice:
- The output is always a clean dict — no parsing gymnastics.
- The keys match the schema exactly.
- Enum values stay within the defined set.
- Pydantic validation passes every time.

### Part C — Inspect the difference

Look at the two scripts side by side:
- `naive_json.py` uses free text and hopes the model returns JSON.
- `structured_output.py` uses a tool schema and `toolChoice` to
  guarantee the shape.

## How to verify

- `naive_json.py` may occasionally fail to parse or include unexpected
  formatting.
- `structured_output.py` should produce a Pydantic-validated
  `TicketClassification` object every time with:
  - `category` — one of: billing, technical, account, general
  - `priority` — one of: high, medium, low
  - `summary` — a non-empty string
