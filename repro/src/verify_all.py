#!/usr/bin/env python3
"""Fixed run-command entrypoint for the qXlovWytwg reproduction.

On the baseline branch this delegates to the original finite-certificate
verifier (``verify_aggregation.py``) to establish reference numbers.  Child
experiment branches override this same path with their own (rigorous) verifier,
so every node runs the *same command* over *different code*.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    toy = ROOT / "repro" / "src" / "verify_aggregation.py"
    out = args.output_dir / "verification.json"
    rc = subprocess.call([sys.executable, str(toy), "--output", str(out)])
    if rc != 0:
        print("verify_aggregation.py failed", file=sys.stderr)
        return rc
    print(json.dumps({"entrypoint": "verify_all", "delegated_to": str(toy)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
