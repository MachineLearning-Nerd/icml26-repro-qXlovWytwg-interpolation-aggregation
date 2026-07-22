#!/usr/bin/env python3
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
verification = ROOT / "outputs" / "verification.json"
subprocess.run([sys.executable, "repro/src/verify_aggregation.py", "--output", str(verification)], cwd=ROOT, check=True)
subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "repro/tests", "-v"], cwd=ROOT, check=True)
proof = json.loads(verification.read_text())
payload = {"paper": "qXlovWytwg", "tests_passed": True, "claims_passed": len(proof["claims"]),
           "publication_gate_passed": proof["all_claims_passed"] and len(proof["claims"]) == 6}
(ROOT / "outputs" / "publication_gate.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
print(json.dumps(payload, sort_keys=True))
if not payload["publication_gate_passed"]: raise SystemExit(1)
