"""
Shared Bedrock runtime client initialization.

All exercises import from here so the model ID, region, and client
configuration live in one place.  Override defaults with environment
variables or a .env file in the repo root.

Usage:
    from shared.bedrock_client import client, MODEL_ID
"""

import os
import boto3
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
except ImportError:
    pass

MODEL_ID = os.environ.get(
    "MODEL_ID",
    "us.anthropic.claude-sonnet-4-20250514",
)

AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

client = boto3.client("bedrock-runtime", region_name=AWS_REGION)
