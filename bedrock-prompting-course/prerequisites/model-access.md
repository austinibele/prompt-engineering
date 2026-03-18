# Enabling Model Access in Bedrock

Before you can call a model through the Bedrock runtime API, you must
**request access** to it in the AWS console.

## Steps

1. Open the [Amazon Bedrock console](https://console.aws.amazon.com/bedrock/).
2. In the left nav, choose **Model access**.
3. Click **Manage model access**.
4. Find **Anthropic → Claude Sonnet 4** (or whichever variant your
   team uses) and check the box.
5. Click **Request model access** and wait for status to change to
   **Access granted**.

Cross-region inference profiles (model IDs that start with `us.`) route
to the best available region automatically.  If your organization uses
cross-region profiles, confirm that access is enabled in the base region
for the model.

## Verify from the CLI

```bash
aws bedrock get-foundation-model \
    --model-identifier anthropic.claude-sonnet-4-20250514 \
    --region us-east-1
```

If the model is available, you'll see its details.  A `ResourceNotFoundException`
means access has not been granted yet.

## Troubleshooting

| Symptom | Likely cause |
|---------|-------------|
| `AccessDeniedException` | IAM policy missing `bedrock:InvokeModel` / `bedrock:Converse` |
| `ResourceNotFoundException` | Model access not yet enabled in Bedrock console |
| `ValidationException` with "model not supported" | Wrong model ID or region — double-check `.env` |
