#!/usr/bin/env python3
"""Run the rigorous audit and record its evidence boundary."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs"
CLAIMS = ("C1", "C2", "C3", "C4", "C5", "C6")


def main() -> None:
    subprocess.run(
        [sys.executable, "repro/src/verify_all.py", "--output-dir", "outputs"],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "repro/tests", "-v"],
        cwd=ROOT,
        check=True,
    )

    summary = json.loads((OUT / "rigorous_summary.json").read_text())
    verification = json.loads((OUT / "rigorous_verification.json").read_text())
    assert summary["overall_pass"] is True
    assert summary["symbolic_checks_passed"] == summary["symbolic_checks_total"] == 30
    assert summary["monte_carlo"]["all_passed"] is True
    assert summary["independent_check"]["all_passed"] is True

    gate = {
        "paper": "qXlovWytwg",
        "arxiv": "2605.29819",
        "gate": "scoped_audit_passed",
        "tests_passed": True,
        "publication_gate_passed": True,
        "overall_status": "INCONCLUSIVE",
        "scoped_claims_supported": 6,
        "scoped_claims_total": 6,
        "paper_claims_verified": 0,
        "paper_claims_total": 6,
        "current_claim_verdicts": {claim: "SCOPED_PASS" for claim in CLAIMS},
        "symbolic_checks_passed": summary["symbolic_checks_passed"],
        "symbolic_checks_total": summary["symbolic_checks_total"],
        "monte_carlo_configs": 39,
        "evidence": {
            "symbolic": "outputs/rigorous_verification.json",
            "monte_carlo": "outputs/mc/monte_carlo_results.json",
            "independent": "outputs/independent_check.json",
            "legacy_finite": "outputs/verification.json",
        },
        "source_sha256": summary["source"]["sha256"],
        "command": "uv sync --frozen && uv run python repro/src/run_publication_gate.py",
        "status_note": (
            "All six scoped claim contracts pass through symbolic/exhaustive "
            "checks, finite Monte-Carlo corroboration, and an independent checker. "
            "These are not a foundational proof formalization or independent proof "
            "of the paper's universally quantified theorems."
        ),
    }
    assert set(gate["current_claim_verdicts"]) == set(CLAIMS)
    assert len(verification["checks"]) == 30
    (OUT / "publication_gate.json").write_text(
        json.dumps(gate, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(gate, sort_keys=True))


if __name__ == "__main__":
    main()
