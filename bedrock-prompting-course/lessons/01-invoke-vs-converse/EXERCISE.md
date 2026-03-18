# Exercise 1 — InvokeModel vs Converse

## Goal

Run the same classification task through both `InvokeModel` and
`Converse`, then compare the request shapes and developer experience.

## Setup

Make sure your environment is configured (see `prerequisites/setup.md`).

## Steps

### Part A — Run the InvokeModel example

```bash
export PYTHONPATH=$(pwd)
python lessons/01-invoke-vs-converse/solution/invoke_model_example.py
```

Observe:
- The raw JSON body you had to construct.
- The response comes back as a byte stream that you `json.loads`.
- Token usage and stop reason are buried inside the model-specific
  response shape.

### Part B — Run the Converse example

```bash
python lessons/01-invoke-vs-converse/solution/converse_example.py
```

Observe:
- No `json.dumps` / `json.loads` — the SDK handles serialisation.
- System prompt is a first-class parameter.
- `inferenceConfig` is a clean dict, not embedded in the body.
- `response["output"]["message"]["content"]` has a consistent shape.

### Part C — Build it yourself (starter)

Open `lessons/01-invoke-vs-converse/starter/converse_exercise.py`.
The InvokeModel call is already complete.  Fill in the `# TODO` section
to make the equivalent Converse call.

## How to verify

Both scripts should classify the sample ticket as a **billing** issue.
The exact wording will vary, but the classification category should be
consistent across both paths.

Compare:
1. Lines of code required for each approach.
2. How easy it would be to swap the model ID in each version.
3. Where inference config lives in each request.
