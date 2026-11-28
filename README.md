# CoreNova Cloud IAM & IaC Security Audit — MCP & CI/CD Gate Starter

> **1080p Architecture & Demo Walkthrough (YouTube):** https://www.youtube.com/watch?v=OxuhwZJxIUs

Drop-in **MCP client config + GitHub Actions PR gate** for running the exact same sub-15ms deterministic cloud security audit engine both inside your AI coding agent (Claude Code, Cursor, Amazon Bedrock Agents) and inside CI/CD—zero data retention.

## Covered Rules (25+ Deterministic Checks)
- **AWS IAM JSON (`/v1/scan/iam`):** Wildcard admin (`Action: *` + `Resource: *`), sensitive service wildcards (`iam:*`, `kms:*`, `sts:*`), `iam:PassRole` privilege escalation, `NotAction` bypasses, public `Principal: *`.
- **Terraform & CloudFormation (`/v1/scan/iac`):** `0.0.0.0/0` SSH/RDP/DB security groups, public S3 ACLs, disabled EBS/RDS encryption, publicly accessible RDS, IMDSv1 (`http_tokens = optional`), hardcoded AWS `AKIA`/`ASIA` keys.
- **Kubernetes & Dockerfiles (`/v1/scan/k8s`):** `privileged: true`, `hostNetwork`/`hostPID`, root UID `0`, `cluster-admin` bindings, `:latest` tags, `curl | sh`.

## Live Zero-Retention Sandbox
- Endpoint: `https://audit.corenovacloud.com`
- Health: `https://audit.corenovacloud.com/health`
- Streamable HTTP MCP: `https://audit.corenovacloud.com/mcp`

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
