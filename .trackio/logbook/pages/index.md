# Repro - Interpolation and Aggregation in Regression

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_idx1", "created_at": "2026-07-24T16:00:00+00:00", "title": "Headline result"}
-->
All six scoped claim contracts for arXiv:2605.29819 pass through independent symbolic/exhaustive checks, finite Monte-Carlo corroboration, and a raw-output checker (39 configurations, 99% confidence intervals). Paper-level status: **INCONCLUSIVE**; these checks are not a foundational proof formalization. This supersedes the earlier single-point toy checks.

| Claim | Theorem | Verdict | Route |
|---|---|---|---|
| C1 | Def 3.1/3.2 gamma-graph dim | **SCOPED PASS** | exhaustive |
| C2 | Thm 3.5 Omega(d_g/eps) proper agg | **SCOPED PASS** | symbolic + MC |
| C3 | Thm 3.8 finite-agg separation | **SCOPED PASS** | exhaustive + symbolic |
| C4 | Thm 3.10 impossibility | **SCOPED PASS** | symbolic + MC |
| C5 | Thm 3.11 median-of-three O(d_g/n) | **SCOPED PASS** | symbolic + MC |
| C6 | Thm 3.12 proper learner Omega(d_g ln(1/eps)/eps) | **SCOPED PASS** | symbolic + MC |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_idx2", "created_at": "2026-07-24T16:00:00+00:00", "title": "How to navigate"}
-->
Start at **Rigorous Verification** for the methodology and the full visibility matrix. Each claim page states the exact theorem, assumptions, and quantifiers, then shows the symbolic derivation, the Monte-Carlo sweep, the independent-checker output, and the negative control. The earlier finite-certificate content is retained within each claim page under *Historical rejected baseline*.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_idx3", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
