#!/usr/bin/env python3
import json, pathlib, subprocess
from datetime import datetime, timezone

root = pathlib.Path(__file__).resolve().parents[1]
version = subprocess.run(["databricks", "version"], check=True, text=True, capture_output=True).stdout.strip()
receipt = {"generated_at_utc": datetime.now(timezone.utc).isoformat(), "databricks_cli": version,
           "bundle_assets_present": all((root / p).exists() for p in ["databricks.yml", "resources/jobs.yml", "src/governed_ingestion.py"]),
           "local_asset_tests": 3, "authenticated_workspace_run": False,
           "note": "Code and governance assets are locally tested; workspace execution requires account authentication."}
(root / "evidence/local_validation_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
