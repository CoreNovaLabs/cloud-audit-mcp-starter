# CoreNova Cloud IAM & IaC Security Audit — MCP & CI/CD Gate Starter

> **Now PUBLIC on AWS Marketplace** (`Starter $29/mo · Team $99/mo · Business $299/mo`): https://aws.amazon.com/marketplace/seller-profile?id=seller-kbf3ztbtbdc5o  
> **1080p Architecture & Demo Walkthrough (YouTube):** https://www.youtube.com/watch?v=DyHZ3D2HNZ8

Drop-in **MCP client config + GitHub Actions PR gate** for running the exact same sub-15ms deterministic cloud security audit engine both inside your AI coding agent (Claude Code, Cursor, Amazon Bedrock Agents) and inside CI/CD—zero data retention.

## Covered Rules (38+ Deterministic Checks · v1.4.0)
- **Amazon Bedrock Cost-Boundary & Model-Scope Guardrails (`v1.4.0`):** Flags `bedrock:*`, `bedrock:CreateProvisionedModelThroughput`, and `bedrock:CreateModelCustomizationJob` on `Resource: "*"` without conditions (`IAM_BEDROCK_COST_COMMITMENT`), unscoped `bedrock:InvokeModel*` / `Converse*` on `*` or `foundation-model/*` (`IAM_BEDROCK_UNSCOPED_INVOKE`), plus Terraform/CFN `aws_bedrock_provisioned_model_throughput` (`IAC_BEDROCK_PROVISIONED_THROUGHPUT`) and inline wildcard Bedrock policies (`IAC_BEDROCK_WILDCARD_INVOKE`).
- **Cross-Account S3 + KMS + SCP + AssumeRole Effective Access (`/v1/scan/s3-access`, `v1.3.0`):** Computes effective read access across S3 bucket policies, KMS key policies (`kms:Decrypt`), IAM identity policies, Organization SCPs, and `sts:AssumeRole` trust policies—detecting `S3_PUBLIC_POLICY_READ`, `KMS_WILDCARD_PRINCIPAL_DECRYPT`, `TRUST_PUBLIC_ASSUME_ROLE`, `TRUST_UNCONDITIONED_ASSUME_ROLE`, and `S3_UNEXPECTED_EFFECTIVE_READER`.
- **AWS IAM JSON (`/v1/scan/iam`):** Wildcard admin (`Action: *` + `Resource: *`), sensitive service wildcards (`iam:*`, `kms:*`, `sts:*`), `iam:PassRole` privilege escalation, **cross-statement indirect privilege escalation (`iam:PassRole` + `lambda:CreateFunction` / `ec2:RunInstances` / `ecs:RegisterTaskDefinition` on `*`)**, `NotAction` bypasses, public `Principal: *`.
- **Terraform & CloudFormation (`/v1/scan/iac`):** `0.0.0.0/0` SSH/RDP/DB security groups, public S3 ACLs, disabled EBS/RDS encryption, publicly accessible RDS, IMDSv1 (`http_tokens = optional`), hardcoded AWS `AKIA`/`ASIA` keys.
- **Kubernetes & Dockerfiles (`/v1/scan/k8s`):** `privileged: true`, `hostNetwork`/`hostPID`, **`hostPath` volume mounts**, **dangerous Linux capabilities (`CAP_SYS_ADMIN` / `SYS_PTRACE` / `NET_ADMIN` / `ALL` in `add`, zero false positives on `drop: ["ALL"]`)**, **`automountServiceAccountToken` left enabled/omitted**, root UID `0`, `cluster-admin` bindings, `:latest` tags, `curl | sh`.

## Live Zero-Retention Sandbox (v1.4.0 · Exact Line Numbers + SARIF 2.1.0)
- Endpoint: `https://audit.corenovacloud.com`
- Health: `https://audit.corenovacloud.com/health`
- Streamable HTTP MCP: `https://audit.corenovacloud.com/mcp` (`audit_aws_iam_policy`, `audit_s3_kms_effective_access`, `audit_iac_template`, `audit_k8s_or_dockerfile`, `audit_to_sarif`)
- Cross-Account S3 + KMS Effective Access: `POST https://audit.corenovacloud.com/v1/scan/s3-access`
- GitHub Code Scanning SARIF 2.1.0: `POST https://audit.corenovacloud.com/v1/scan/sarif` (also `?format=sarif` on all scan endpoints)

## GitHub Code Scanning SARIF PR Gate
Drop `.github/workflows/corenova-sarif-gate.yml` + `examples/python/sarif_gate.py` into any repository to run the **exact same deterministic rule engine** used by your AI coding agent over MCP, emit OASIS SARIF 2.1.0 with exact `startLine` locations, annotate PR diffs via `github/codeql-action/upload-sarif@v3`, and block merges on critical/high risks.

## MCP Client Configuration (`examples/mcp/mcp-config.json`)
```json
{
  "mcpServers": {
    "corenova-cloud-audit": {
      "type": "http",
      "url": "https://audit.corenovacloud.com/mcp"
    }
  }
}
```

## Quick Test (`curl`)
```bash
curl -s -X POST https://audit.corenovacloud.com/v1/scan/iam \
  -H "Content-Type: application/json" \
  -d '{"policy":{"Statement":[{"Effect":"Allow","Action":"*","Resource":"*"}]}}'

# v1.3.0: Cross-account S3 + KMS + SCP + AssumeRole effective read access
curl -s -X POST https://audit.corenovacloud.com/v1/scan/s3-access \
  -H "Content-Type: application/json" \
  -d '{"bucket_name":"prod-pii","bucket_account_id":"111122223333","bucket_policy":{"Statement":[{"Effect":"Allow","Principal":"*","Action":"s3:GetObject","Resource":"arn:aws:s3:::prod-pii/*"}]},"principals":[{"id":"arn:aws:iam::222233334444:role/VendorRole","expected_access":false,"identity_policy":{"Statement":[{"Effect":"Allow","Action":"s3:GetObject","Resource":"*"}]}}]}'
```

## Consolidated AWS Marketplace Billing
- AWS Marketplace Seller Portfolio: https://aws.amazon.com/marketplace/seller-profile?id=seller-kbf3ztbtbdc5o
- Product Specifications: https://www.corenovacloud.com/en/products/
- Enterprise Support: `support@corenovacloud.com`
