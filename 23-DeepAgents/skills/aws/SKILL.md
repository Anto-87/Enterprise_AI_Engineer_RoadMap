---
name: aws
description: Work with AWS services from Python — S3, Lambda, Bedrock, IAM, boto3 clients, credentials, and cost/region tradeoffs. Use when a task involves AWS infrastructure, boto3 code, deploying to Lambda, calling Bedrock models, or reasoning about IAM permissions.
metadata:
  domain: cloud-infrastructure
---

# AWS Skill

Specialized knowledge for writing correct, secure `boto3`-based code and
reasoning about AWS infrastructure choices.

## When to use

- Reading/writing S3 objects, invoking Lambda, calling Bedrock, or any other
  AWS service from Python.
- Deciding between AWS services for a given need (e.g. persistent agent
  memory in S3/DynamoDB vs. a local store).
- Reviewing or writing IAM policies, roles, or credential handling.
- Estimating cost or picking a region/service tier.

## How to use this skill

1. Read `instructions.md` for credential handling, client vs. resource
   choice, retry/error conventions, and the security rules that must never
   be skipped.
2. Read `examples.md` for worked `boto3` patterns (S3 upload/download,
   Lambda invoke, Bedrock model call, IAM least-privilege policy).
3. Before writing code that touches a real AWS account, confirm with the
   user which account/region/credentials profile is intended — never assume
   production.

## Scope

Covers AWS SDK usage and service selection. For the Python code quality
around that SDK usage (typing, error handling, tests), combine with the
`python` skill.
