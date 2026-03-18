# Exercise 2 — Improve a Weak Prompt

## Goal

Start with a vague, unstructured prompt and iteratively improve it using
the techniques from the lesson: system prompt, constraints, delimiters,
output instructions, and few-shot examples.

## Setup

```bash
export PYTHONPATH=$(pwd)
```

## Steps

### Part A — Run the weak prompt

```bash
python lessons/02-prompt-anatomy/solution/weak_prompt.py
```

Run it 3–4 times.  Notice how the output format and level of detail
vary between runs.  The model is doing its best to interpret a vague
instruction.

### Part B — Run the improved prompt

```bash
python lessons/02-prompt-anatomy/solution/improved_prompt.py
```

Run it 3–4 times.  The output should be consistent in format and
category every time, even if the exact wording varies slightly.

### Part C — Build it yourself (starter)

Open `lessons/02-prompt-anatomy/starter/prompt_exercise.py`.  The weak
prompt is provided.  Improve it step by step:

1. Add a proper system prompt with a role and constraints.
2. Use delimiters to separate the ticket from the instructions.
3. Add explicit output format instructions.
4. Add 2–3 few-shot examples.

## How to verify

After your improvements, the model should:
- Consistently return the **same category** for the same ticket.
- Follow a predictable output format (e.g., just the category name).
- Not include unnecessary explanation unless you asked for it.

Compare the weak and improved versions side by side.  The weak version
will show more variance; the improved version should be stable.
