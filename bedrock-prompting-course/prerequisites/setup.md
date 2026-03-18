# Environment Setup

## Python

You need Python 3.9 or later.

```bash
python --version   # confirm 3.9+
```

## Create a virtual environment

```bash
cd bedrock-prompting-course
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
pip install -r requirements.txt
```

## Configure environment variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

| Variable      | Default                                    | Notes                                     |
|---------------|--------------------------------------------|-------------------------------------------|
| `MODEL_ID`    | `us.anthropic.claude-sonnet-4-20250514`    | Cross-region inference profile for Sonnet 4 |
| `AWS_REGION`  | `us-east-1`                                | Region where your Bedrock access is enabled |
| `AWS_PROFILE` | *(unset — uses default credential chain)*  | Set if you use named AWS CLI profiles       |

## Running exercises

All exercises are designed to be run from the **repo root** so that
`shared/` imports resolve correctly:

```bash
# from bedrock-prompting-course/
python -m lessons.01-invoke-vs-converse.solution.invoke_model_example
```

Or add the repo root to `PYTHONPATH`:

```bash
export PYTHONPATH=$(pwd)
python lessons/01-invoke-vs-converse/solution/invoke_model_example.py
```

## Cost awareness

Every exercise calls Bedrock inference and incurs charges.  The prompts
are kept small on purpose — expect a few dollars total if you run every
exercise once.  Use `maxTokens` to cap output length and keep costs low
during experimentation.
