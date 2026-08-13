#!/usr/bin/env python3
"""Rigorous verification orchestrator for arXiv:2605.29819.

Runs, in order:
  1. the rigorous claim verifiers (symbolic derivation + exhaustive
     combinatorial checks) -> outputs/rigorous_verification.json
  2. the Monte-Carlo corroboration sweeps -> outputs/mc/monte_carlo_results.json
  3. an independent checker that re-derives each claim's threshold from the raw
     outputs and exits nonzero on any contradiction -> outputs/independent_check.json

This is the fixed run-command entrypoint shared by every experiment node; it
exits nonzero if any check fails.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE_ARCHIVE = ROOT / "source" / "arxiv-2605.29819.tar"
SOURCE_SHA256 = "6e752d4e47e65b1c37a3dc6f25c31de059ae4de6d83d40397846ff850fe25aec"
sys.path.insert(0, str(ROOT))

from repro.src.rigorous.evidence import Report, write_json
from repro.src.rigorous import (
    c1_gamma_graph,
    c2_proper_lower,
    c3_finite_agg,
    c4_infinite,
    c5_median_three,
    c6_proper_learner,
)


def run_monte_carlo(output_dir: Path) -> dict:
    mc_path = ROOT / "repro" / "src" / "monte_carlo.py"
    rc = subprocess.call([sys.executable, str(mc_path), "--output-dir", str(output_dir / "mc")])
    if rc != 0:
        return {"all_passed": False, "error": f"monte_carlo exited {rc}"}
    raw = json.loads((output_dir / "mc" / "monte_carlo_results.json").read_text())
    return {"all_passed": bool(raw.get("_meta", {}).get("all_passed", False)),
            "elapsed": raw.get("_meta", {}).get("elapsed_seconds")}


def run_independent_check(output_dir: Path) -> dict:
    chk_path = ROOT / "repro" / "src" / "independent_check.py"
    rc = subprocess.call([sys.executable, str(chk_path), "--output-dir", str(output_dir)])
    if rc != 0:
        return {"all_passed": False, "error": f"independent_check exited {rc}"}
    return json.loads((output_dir / "independent_check.json").read_text())


def verify_source_archive() -> dict:
    if not SOURCE_ARCHIVE.is_file():
        raise FileNotFoundError(f"missing pinned source archive: {SOURCE_ARCHIVE}")
    digest = hashlib.sha256(SOURCE_ARCHIVE.read_bytes()).hexdigest()
    if digest != SOURCE_SHA256:
        raise ValueError(f"source archive hash mismatch: {digest}")
    return {"archive": str(SOURCE_ARCHIVE.relative_to(ROOT)), "sha256": digest}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs")
    parser.add_argument("--no-mc", action="store_true", help="skip Monte-Carlo + independent check")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    source = verify_source_archive()
    report = Report()
    t0 = time.time()
    for mod in (c1_gamma_graph, c2_proper_lower, c3_finite_agg, c4_infinite,
                c5_median_three, c6_proper_learner):
        print(f"== {mod.__name__.split('.')[-1]} ==", flush=True)
        mod.verify(report)
    report.assert_all_pass()
    write_json(report, args.output_dir / "rigorous_verification.json")

    mc_ok = True
    chk_ok = True
    mc_summary = {"all_passed": True, "skipped": True}
    chk_summary = {"all_passed": True, "skipped": True}
    if not args.no_mc:
        mc = run_monte_carlo(args.output_dir)
        mc_summary = {"all_passed": mc.get("all_passed", False), "skipped": False,
                      "elapsed": (mc.get("_meta", {}) or {}).get("elapsed_seconds")}
        report.assert_all_pass()  # symbolic still must pass
        if not mc_summary["all_passed"]:
            print("Monte-Carlo corroboration FAILED", file=sys.stderr)
            mc_ok = False
        chk = run_independent_check(args.output_dir)
        chk_summary = {"all_passed": chk.get("all_passed", False), "skipped": False}
        if not chk_summary["all_passed"]:
            print("Independent checker FAILED", file=sys.stderr)
            chk_ok = False

    summary = {
        "paper": "qXlovWytwg",
        "arxiv": "2605.29819",
        "source": source,
        "symbolic_checks_passed": sum(1 for c in report.checks if c.passed),
        "symbolic_checks_total": len(report.checks),
        "monte_carlo": mc_summary,
        "independent_check": chk_summary,
        "overall_pass": bool(mc_ok and chk_ok),
        "elapsed_seconds": round(time.time() - t0, 3),
    }
    (args.output_dir / "rigorous_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if (summary["overall_pass"] or args.no_mc) else 1


if __name__ == "__main__":
    raise SystemExit(main())
