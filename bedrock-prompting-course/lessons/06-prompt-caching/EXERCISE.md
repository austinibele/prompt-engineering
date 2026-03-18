# Exercise 6 — Prompt Caching

## Goal

Demonstrate prompt caching with a large system-prompt context.  Measure
the difference between the first call (cache write) and subsequent calls
(cache read) in both latency and token accounting.

## Setup

```bash
export PYTHONPATH=$(pwd)
```

## Steps

### Part A — Run the caching demo

```bash
python lessons/06-prompt-caching/solution/prompt_caching.py
```

The script:
1. Loads a large company policy document (~2,000+ tokens) as context.
2. Sends three different questions against that same context.
3. Prints latency and cache metrics for each call.

### Part B — Read the metrics

For each of the three calls, check:
- **Call 1:** `cacheWriteInputTokenCount` should be > 0 (the prefix
  was processed and cached).
- **Calls 2 and 3:** `cacheReadInputTokenCount` should be > 0 (the
  prefix was served from cache).
- Compare the `latencyMs` field across calls.  Calls 2 and 3 should
  be noticeably faster.

### Part C — Experiment

- Try changing one word in the system prompt between calls.  The cache
  invalidates because the prefix is no longer identical.
- Try removing the `cachePoint` marker.  The cache won't activate.
- Try with a very short system prompt (< 100 words).  Caching won't
  trigger because the prefix is below the minimum token threshold.

## How to verify

- Call 1 shows `cacheWriteInputTokenCount > 0`.
- Calls 2–3 show `cacheReadInputTokenCount > 0`.
- Calls 2–3 should be faster than call 1 (though the magnitude depends
  on network conditions and model load).
