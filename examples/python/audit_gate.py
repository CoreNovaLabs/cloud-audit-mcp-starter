"""Fail CI/CD builds if IAM/Terraform/K8s files trigger CRITICAL or block decisions."""
import json
import os
import sys
import urllib.request
from pathlib import Path

AUDIT_URL = os.getenv("CORENOVA_AUDIT_URL", "https://audit.corenovacloud.com/v1/audit")
API_KEY = os.getenv("CORENOVA_AUDIT_API_KEY", "")


def audit_file(path: Path) -> dict:
    headers = {"Content-Type": "application/json"}
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"
    req = urllib.request.Request(
        AUDIT_URL,
        data=json.dumps({"content": path.read_text(encoding="utf-8")}).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    blocked = False
    for arg in sys.argv[1:]:
        p = Path(arg)
        res = audit_file(p)
        print(f"{p}: action={res['action']} risk_score={res['risk_score']} findings={res['findings_count']}")
        for f in res.get("findings", []):
            print(f"  - [{f['severity']}] {f['rule_id']}: {f['message']}")
        if res["action"] == "block":
            blocked = True
    sys.exit(1 if blocked else 0)
