# Amazon Bedrock Prompting — Engineering Education Course

A hands-on, code-first course for software engineers who need to
understand prompt engineering and the Amazon Bedrock runtime APIs.

## Who this is for

Software engineers who already know how to write code but want a clear,
demystified understanding of how to work with LLMs through Bedrock's
runtime client.

## What you'll learn

This course follows a progression that mirrors how Bedrock's inference
capabilities evolved — and how modern prompting practices matured:

```
plain text prompt
  → better prompt design (structure, examples, constraints)
    → structured messages (Converse API)
      → controllable inference (parameters)
        → reliable structured results (schema-constrained output)
          → tool-mediated actions (tool use loop)
            → latency/cost optimization (prompt caching)
              → production safeguards (guardrails)
```

By the end, you'll understand not just how to write prompts, but how
to build reliable, production-quality Bedrock integrations.

## Modules

| # | Module | What you'll do |
|---|--------|---------------|
| 1 | [InvokeModel vs Converse](lessons/01-invoke-vs-converse/) | Compare the two Bedrock inference paths side by side |
| 2 | [Prompt Anatomy](lessons/02-prompt-anatomy/) | Turn a vague prompt into a structured, reliable one |
| 3 | [Inference Parameters](lessons/03-inference-parameters/) | See how temperature, maxTokens, and stopSequences change output |
| 4 | [Structured Output](lessons/04-structured-output/) | Move from fragile JSON prompting to schema-guaranteed output |
| 5 | [Tool Use](lessons/05-tool-use/) | Implement a full tool call loop with mock data |
| 6 | [Prompt Caching](lessons/06-prompt-caching/) | Measure latency and cost savings from caching a large context |
| 7 | [Capstone](lessons/07-capstone/) | Build a support ticket triage system combining all techniques |
| 8 | [Guardrails](lessons/08-guardrails/) | Understand production safety controls and AI Central |

## Quick start

```bash
# Clone and set up
git clone <repo-url>
cd bedrock-prompting-course
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your MODEL_ID and AWS_REGION

# Run the first exercise
export PYTHONPATH=$(pwd)
python lessons/01-invoke-vs-converse/solution/converse_example.py
```

## Prerequisites

- Python 3.9+
- AWS credentials configured ([details](prerequisites/aws-auth.md))
- Bedrock model access enabled ([details](prerequisites/model-access.md))
- Full setup guide: [prerequisites/setup.md](prerequisites/setup.md)

## Default model

All exercises default to **Claude Sonnet 4** via cross-region inference:

```
MODEL_ID=us.anthropic.claude-sonnet-4-20250514
```

This is configurable via the `.env` file.

## Cost

The exercises use small prompts and low `maxTokens` settings.  Expect a
few dollars total if you run every exercise once.

## Repository structure

```
bedrock-prompting-course/
  README.md                          ← you are here
  requirements.txt
  .env.example
  prerequisites/
    setup.md
    aws-auth.md
    model-access.md
  shared/
    bedrock_client.py                ← client init, reads from .env
    converse_helpers.py              ← Converse request/response helpers
    pretty_print.py                  ← terminal output formatting
  lessons/
    01-invoke-vs-converse/
      LESSON.md                      ← concept narrative
      EXERCISE.md                    ← hands-on instructions
      starter/                       ← code with TODOs (where applicable)
      solution/                      ← complete working code
    02-prompt-anatomy/
    03-inference-parameters/
    04-structured-output/
    05-tool-use/
    06-prompt-caching/
    07-capstone/
    08-guardrails/
```

## How to use this course

**Workshop delivery:** Work through modules in order.  Each module takes
15–30 minutes.  The full course fits in a half-day workshop.

**Self-study:** Clone the repo, read each LESSON.md, run the solutions,
then try the starter exercises.

**Reference:** Come back later and grab the solution code as a starting
point for your own Bedrock integrations.

## Key distinctions this course teaches

- Prompt text vs request structure
- Request structure vs inference parameters
- Structured output vs naive JSON prompting
- Model output vs application-controlled tool execution
- Better prompting vs better runtime controls
- Better prompting vs cost/latency optimization
- Prompt engineering vs safety/guardrails
