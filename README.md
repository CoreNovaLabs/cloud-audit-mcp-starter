# CoreNova Cloud IAM & IaC Security Audit — MCP & CI/CD Gate Starter

> **1080p Architecture & Demo Walkthrough (YouTube):** https://www.youtube.com/watch?v=OxuhwZJxIUs

Drop-in **MCP client config + GitHub Actions PR gate** for running the exact same sub-15ms deterministic cloud security audit engine both inside your AI coding agent (Claude Code, Cursor, Amazon Bedrock Agents) and inside CI/CD—zero data retention.

## Covered Rules (29+ Deterministic Checks · v1.2.0)
- **AWS IAM JSON (`/v1/scan/iam`):** Wildcard admin (`Action: *` + `Resource: *`), sensitive service wildcards (`iam:*`, `kms:*`, `sts:*`), `iam:PassRole` privilege escalation, **cross-statement indirect privilege escalation (`iam:PassRole` + `lambda:CreateFunction` / `ec2:RunInstances` / `ecs:RegisterTaskDefinition` on `*`)**, `NotAction` bypasses, public `Principal: *`.
- **Terraform & CloudFormation (`/v1/scan/iac`):** `0.0.0.0/0` SSH/RDP/DB security groups, public S3 ACLs, disabled EBS/RDS encryption, publicly accessible RDS, IMDSv1 (`http_tokens = optional`), hardcoded AWS `AKIA`/`ASIA` keys.
- **Kubernetes & Dockerfiles (`/v1/scan/k8s`):** `privileged: true`, `hostNetwork`/`hostPID`, **`hostPath` volume mounts**, **dangerous Linux capabilities (`CAP_SYS_ADMIN` / `SYS_PTRACE` / `NET_ADMIN` / `ALL` in `add`, zero false positives on `drop: ["ALL"]`)**, **`automountServiceAccountToken` left enabled/omitted**, root UID `0`, `cluster-admin` bindings, `:latest` tags, `curl | sh`.

## Live Zero-Retention Sandbox (v1.2.0 · Exact Line Numbers + SARIF 2.1.0)
- Endpoint: `https://audit.corenovacloud.com`
- Health: `https://audit.corenovacloud.com/health`
- Streamable HTTP MCP: `https://audit.corenovacloud.com/mcp` (`audit_aws_iam_policy`, `audit_iac_template`, `audit_k8s_or_dockerfile`, `audit_to_sarif`)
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
```

## Consolidated AWS Marketplace Billing
- AWS Marketplace Seller Portfolio: https://aws.amazon.com/marketplace/seller-profile?id=seller-kbf3ztbtbdc5o
- Product Specifications: https://www.corenovacloud.com/en/products/
- Enterprise Support: `support@corenovacloud.com`
