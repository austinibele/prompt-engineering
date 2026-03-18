# AWS Authentication

The exercises use `boto3`, which resolves credentials through the
[standard AWS credential chain](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html):

1. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`)
2. Shared credentials file (`~/.aws/credentials`)
3. AWS config file / named profiles (`~/.aws/config`)
4. IAM role (EC2 instance profile, ECS task role, etc.)
5. AWS SSO

## Quickest path — SSO login

If your organization uses AWS IAM Identity Center (SSO):

```bash
aws sso login --profile your-profile-name
export AWS_PROFILE=your-profile-name
```

Then either set `AWS_PROFILE` in your `.env` or export it in your shell.

## Verify access

```bash
aws bedrock list-foundation-models --region us-east-1 \
    --query 'modelSummaries[?contains(modelId, `claude`)].modelId' \
    --output table
```

You should see at least one Claude model listed.  If not, check
[model-access.md](model-access.md) for how to enable model access.

## Required IAM permissions

The calling identity needs at minimum:

- `bedrock:InvokeModel`
- `bedrock:Converse`

These are typically granted by the `AmazonBedrockFullAccess` managed
policy or a scoped-down equivalent.
