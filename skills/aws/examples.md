# AWS — Examples

## 1. Credentials via `.env`, matching this project's existing pattern

```python
import os
from dotenv import load_dotenv

load_dotenv()
# boto3 reads AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY / AWS_DEFAULT_REGION
# from the environment automatically — no need to pass them explicitly.
assert os.getenv("AWS_DEFAULT_REGION"), "set AWS_DEFAULT_REGION in .env"
```

## 2. S3 upload/download with explicit error handling

```python
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")


def upload_text(bucket: str, key: str, content: str) -> None:
    s3.put_object(Bucket=bucket, Key=key, Body=content.encode("utf-8"))


def download_text(bucket: str, key: str) -> str | None:
    try:
        response = s3.get_object(Bucket=bucket, Key=key)
    except ClientError as e:
        if e.response["Error"]["Code"] == "NoSuchKey":
            return None
        raise
    return response["Body"].read().decode("utf-8")
```

## 3. Invoking a Lambda function

```python
import json
import boto3

lambda_client = boto3.client("lambda")


def invoke(function_name: str, payload: dict) -> dict:
    response = lambda_client.invoke(
        FunctionName=function_name,
        InvocationType="RequestResponse",
        Payload=json.dumps(payload).encode("utf-8"),
    )
    return json.loads(response["Payload"].read())
```

## 4. Calling a Bedrock model

```python
import json
import boto3

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")


def ask_bedrock(prompt: str, model_id: str = "anthropic.claude-sonnet-5-5") -> str:
    body = json.dumps(
        {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": prompt}],
        }
    )
    response = bedrock.invoke_model(modelId=model_id, body=body)
    payload = json.loads(response["body"].read())
    return payload["content"][0]["text"]
```

## 5. Least-privilege IAM policy (S3 read on one prefix)

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::my-agent-bucket/reports/*"
    }
  ]
}
```

## 6. Wiring S3 as a deep-agent backend's storage (conceptual)

When persistent, cross-machine agent memory is needed and a database isn't
the preference, back a `FilesystemBackend`-style root with an S3-synced
directory, or write a thin custom backend that calls `upload_text` /
`download_text` above under the `BackendProtocol` the `deepagents` library
expects (see the `langgraph` skill for the backend protocol itself).
