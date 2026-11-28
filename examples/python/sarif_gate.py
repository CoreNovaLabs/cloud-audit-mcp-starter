#!/usr/bin/env python3
"""Scan changed IAM/IaC/K8s/Docker files via CoreNova Cloud Audit and emit SARIF 2.1.0."""

import json
import os
import sys
import urllib.request
from pathlib import Path

API_URL = os.getenv("CORENOVA_AUDIT_URL", "https://audit.corenovacloud.com/v1/scan/sarif")
API_KEY = os.getenv("CORENOVA_AUDIT_API_KEY", "").strip()
OUT_PATH = os.getenv("CORENOVA_SARIF_OUT", "corenova-audit.sarif")


def main() -> int:
    paths = [Path(p) for p in sys.argv[1:] if Path(p).is_file()]
    if not paths:
        print("No existing files provided to scan.")
        return 0

    files = [{"filename": str(p), "content": p.read_text(encoding="utf-8", errors="ignore")} for p in paths]
    headers = {"Content-Type": "application/json", "User-Agent": "CoreNovaSarifGate/1.1"}
    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"

    req = urllib.request.Request(API_URL, data=json.dumps({"files": files}).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        sarif_raw = resp.read().decode("utf-8")
        action = resp.headers.get("x-corenova-action", "allow")
        findings_count = resp.headers.get("x-corenova-findings-count", "0")

    Path(OUT_PATH).write_text(sarif_raw, encoding="utf-8")
    print(f"CoreNova SARIF gate -> action={action} findings={findings_count} output={OUT_PATH}")
    return 1 if action == "block" else 0


if __name__ == "__main__":
    raise SystemExit(main())
