# Exercise 3 — Inference Parameters

## Goal

Run the same prompt with different inference parameter configurations
and observe how they affect the model's output.

## Setup

```bash
export PYTHONPATH=$(pwd)
```

## Steps

### Part A — Run the parameter comparison

```bash
python lessons/03-inference-parameters/solution/inference_params.py
```

The script sends the same prompt four times with different settings:

1. `temperature=0, maxTokens=256` — deterministic, full response
2. `temperature=1, maxTokens=256` — creative, full response
3. `temperature=0, maxTokens=16`  — deterministic, truncated
4. `temperature=0, maxTokens=256, stopSequences=["\\n"]` — stops at first newline

### Part B — Observe the differences

For each configuration, note:
- Does the classification change between configs 1 and 2?
- Does config 3 cut off mid-response?
- Does config 4 produce a tighter response?

### Part C — Experiment

Try modifying the script:
- Set `topP=0.1` alongside `temperature=1`.  Does it constrain the
  creative output?
- Run config 2 (temperature=1) five times.  How much does the output
  vary?

## How to verify

- Config 1 should produce a stable, consistent classification.
- Config 2 may vary in wording (and occasionally in category) across
  runs.
- Config 3 should be visibly truncated.
- Config 4 should produce a single-line response.
