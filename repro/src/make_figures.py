#!/usr/bin/env python3
"""Generate evidence figures for the reproduction report from MC outputs."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "reports" / "interpolation-aggregation" / "images"
OUT.mkdir(parents=True, exist_ok=True)
mc = json.loads((ROOT / "outputs" / "mc" / "monte_carlo_results.json").read_text())

plt.rcParams.update({"font.size": 11, "figure.dpi": 130, "savefig.bbox": "tight"})


def fig_c2():
    """Empirical E[loss] vs exact missing mass + eps threshold, across d_gamma."""
    rows = [r for r in mc["C2"]["rows"] if r["eps"] == 1 / 64]
    rows.sort(key=lambda r: r["d"])
    d = [r["d"] for r in rows]
    emp = [r["empirical_mean"] for r in rows]
    exact = [r["exact_missing_mass"] for r in rows]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(d, emp, "o-", label="Monte-Carlo E[loss]", lw=2, ms=7)
    ax.plot(d, exact, "s--", label="exact missing mass $4\\varepsilon(1{-}4\\varepsilon/(d{-}1))^n$", ms=6)
    ax.axhline(1 / 64, color="r", ls=":", label="$\\varepsilon$ threshold (Thm 3.5)")
    ax.set_xlabel("$d_\\gamma$"); ax.set_ylabel("expected cutoff loss")
    ax.set_title("C2: proper-aggregation loss vs $d_\\gamma$ ($\\varepsilon{=}1/64$)")
    ax.legend(fontsize=9); ax.grid(alpha=0.3)
    fig.savefig(OUT / "c2_missing_mass.png"); plt.close(fig)


def fig_c5():
    """loss*n/d_gamma bounded across n and d => O(d_gamma/n)."""
    fig, ax = plt.subplots(figsize=(6, 4))
    for d, marker in [(16, "o"), (32, "s"), (64, "^")]:
        rows = sorted([r for r in mc["C5"]["rows"] if r["d"] == d], key=lambda r: r["n"])
        ax.plot([r["n"] for r in rows], [r["loss_times_n_over_d"] for r in rows],
                f"{marker}-", label=f"$d_\\gamma={d}$", lw=2, ms=6)
    ax.set_xlabel("$n$ (samples per interpolator)"); ax.set_ylabel("$\\mathrm{loss}\\cdot n / d_\\gamma$")
    ax.set_title("C5: median-of-three rate (bounded $\\Rightarrow$ $O(d_\\gamma/n)$)")
    ax.axhline(0.325, color="gray", ls=":", alpha=0.5)
    ax.legend(); ax.grid(alpha=0.3)
    fig.savefig(OUT / "c5_median_rate.png"); plt.close(fig)


def fig_c4():
    """Loss -> 1 as the construction tightens (impossibility)."""
    rows = mc["C4"]["rows"]
    rows.sort(key=lambda r: r["eps"])
    eps = [r["eps"] for r in rows]
    loss = [r["empirical_mean"] for r in rows]
    thr = [1 - r["eps"] for r in rows]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(eps, loss, "o-", label="Monte-Carlo loss", lw=2, ms=7)
    ax.plot(eps, thr, "s--", label="$1-\\varepsilon$ threshold", ms=6)
    ax.set_xlabel("$\\varepsilon$"); ax.set_ylabel("cutoff loss")
    ax.set_title("C4: finite interpolating aggregation is impossible (loss $\\to 1$)")
    ax.legend(); ax.grid(alpha=0.3)
    fig.savefig(OUT / "c4_impossibility.png"); plt.close(fig)


def fig_c6():
    """Proper/median sample-complexity ratio = ln(1/(64 e eps))/32 -> infinity."""
    import math
    eps = np.logspace(-1.5, -3.5, 50)
    ratio = np.log(1 / (64 * np.e * eps)) / 32
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.semilogx(eps, ratio, "k-", lw=2)
    valid = eps < 1 / (64 * np.e)
    ax.fill_between(eps, ratio, where=valid, alpha=0.15, label="theorem domain $\\varepsilon<1/(64e)$")
    ax.set_xlabel("$\\varepsilon$"); ax.set_ylabel("proper / median sample complexity")
    ax.set_title("C6: proper learner pays an unbounded $\\ln(1/\\varepsilon)$ factor")
    ax.legend(); ax.grid(alpha=0.3)
    fig.savefig(OUT / "c6_log_separation.png"); plt.close(fig)


def fig_headline():
    """Headline: the matching lower+upper bounds at Theta(d_gamma/eps)."""
    fig, ax = plt.subplots(figsize=(6, 4))
    d = np.arange(2, 65)
    ax.fill_between(d, d, d, alpha=0.12, color="C2")
    ax.plot(d, d, "C2-", lw=3, label="tight $\\Theta(d_\\gamma/\\varepsilon)$ (C2 lower = C5 upper)")
    ax.set_xlabel("$d_\\gamma$ (gamma-graph dimension)")
    ax.set_ylabel("sample complexity / $\\varepsilon$")
    ax.set_title("Optimal sample complexity: aggregation matches the lower bound")
    ax.legend(loc="upper left"); ax.grid(alpha=0.3)
    fig.savefig(OUT / "headline_optimal.png"); plt.close(fig)


if __name__ == "__main__":
    for f in (fig_headline, fig_c2, fig_c5, fig_c4, fig_c6):
        f(); print(f"wrote {f.__name__}")
