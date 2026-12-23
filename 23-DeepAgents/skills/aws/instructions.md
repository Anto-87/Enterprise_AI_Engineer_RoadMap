# AWS — Instructions

## Credentials — never hardcode

- Never write an AWS access key, secret key, or session token into source
  code, a notebook cell, or a committed file. Load credentials from the
  environment (`.env` + `python-dotenv`, matching this project's existing
  pattern of `os.getenv(...)` for `OPENAI_API_KEY`/`GROQ_API_KEY`/
  `TAVILY_API_KEY`), from an AWS CLI profile, or from an execution role
  (Lambda/EC2/ECS) — in that order of preference for local dev vs. deployed
  code.
- Let `boto3` pick up credentials via its default chain
  (`boto3.client("s3")` with no explicit keys) rather than passing
  `aws_access_key_id=`/`aws_secret_access_key=` directly, unless the task
  specifically requires assuming a named profile.
- If a `.env` file holds AWS credentials, confirm it's listed in
  `.gitignore` before touching it.

## Client vs. resource

- Prefer the low-level `boto3.client(...)` for new code: it matches the AWS
  API docs directly, has clearer typing via `boto3-stubs`, and the
  higher-level `resource` API is in maintenance mode upstream.
- Use the resource API only when extending existing code that already uses
  it, to stay consistent.

## Errors and retries

- Catch `botocore.exceptions.ClientError` and branch on
  `error.response["Error"]["Code"]` for expected failure modes (e.g.
  `NoSuchKey`, `AccessDenied`) rather than a bare `except Exception`.
- `boto3` already retries transient errors (throttling, 5xx) by default via
  botocore's retry config — don't hand-roll a retry loop unless a specific
  operation needs a different policy (e.g. longer backoff for Bedrock
  rate limits).

## IAM — least privilege

- Scope any IAM policy to the specific actions and resource ARNs the task
  needs (e.g. `s3:GetObject` on one bucket/prefix), never `"Action": "*"` or
  `"Resource": "*"`, unless the user explicitly asks for a broad policy and
  understands the tradeoff.
- Call out in your answer when a requested policy is broader than the task
  needs, instead of silently writing it as asked.

## Service selection notes

- **S3** — durable blob storage; good fit for large files, agent output
  artifacts, or a `FilesystemBackend`-style root synced to the cloud.
- **DynamoDB** — good fit for structured, low-latency key-value state (e.g.
  a `StoreBackend`-style persistent memory) when a managed Postgres isn't
  the preference.
- **Lambda** — for short-lived, stateless invocations (e.g. a webhook
  receiver or a scheduled job); not for anything needing the full deep-agent
  runtime for more than its timeout.
- **Bedrock** — for calling foundation models through AWS directly (as an
  alternative model provider to OpenAI/Groq/Gemini already used in this
  project); mind per-model region availability before assuming a model is
  callable from a given region.

## Cost awareness

- Default to the smallest instance/tier/model that satisfies the task; name
  the cheaper alternative in your answer when you pick something larger.
- Flag anything that bills per-request at volume (e.g. frequent small S3
  PUTs, high-frequency Lambda invokes) if the task implies a high call rate.

## Checklist before returning AWS code

- [ ] No hardcoded credentials or account IDs.
- [ ] Credential loading matches this project's `.env`/`os.getenv` pattern
      or an explicit, stated profile.
- [ ] IAM policy, if included, is scoped to specific actions/resources.
- [ ] Region is explicit or clearly inherited from the environment/profile,
      not silently assumed.
