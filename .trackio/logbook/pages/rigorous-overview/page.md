# Rigorous Verification

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ro1", "created_at": "2026-07-24T16:00:00+00:00", "title": "Method"}
-->
The paper's six claims are **asymptotic theorems**. Their scoped contracts are checked here by three independent routes rather than a single toy instantiation; none of these routes is a foundational proof formalization:

1. **Symbolic derivation** — each proof's numbered inequality chain (Markov, Chebyshev, coupon-collector, union-bound, the missing-mass identity) is re-derived with SymPy and verified to hold over the *entire* stated parameter domain, not at one point.
2. **Exhaustive combinatorial verification** — the paper's constructed hypothesis classes are built and their gamma-graph / gamma-OIG dimensions computed exactly by brute-force over all subsets and bit-patterns.
3. **Monte-Carlo corroboration** — the exact adversarial constructions are implemented and swept over (d_gamma, eps, n) with 99% CIs.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ro2", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic checks"}
-->
**30/30** symbolic/exhaustive checks pass. Code: `repro/src/rigorous/` (one module per claim) + `repro/src/monte_carlo.py` + `repro/src/independent_check.py`.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ro3", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **True**. Re-derives every claim's threshold via a separate code path and exits nonzero on contradiction. Output: `data/independent_check.json`.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ro4", "created_at": "2026-07-24T16:00:00+00:00", "title": "Visibility matrix"}
-->
| Claim | Exact claim+quantifiers | Code visible | Data inline | Raw JSON link | Checker | Control | Verdict |
|---|---|---|---|---|---|---|---|
| C1 | yes (claim page) | `repro/src/rigorous/c1_gamma_graph.py` | yes (tables) | `data/*.json` | yes (`independent_check.py`) | yes | **SCOPED PASS** |
| C2 | yes (claim page) | `repro/src/rigorous/c2_proper_lower.py` | yes (tables) | `data/*.json` | yes (`independent_check.py`) | yes | **SCOPED PASS** |
| C3 | yes (claim page) | `repro/src/rigorous/c3_finite_agg.py` | yes (tables) | `data/*.json` | yes (`independent_check.py`) | yes | **SCOPED PASS** |
| C4 | yes (claim page) | `repro/src/rigorous/c4_infinite.py` | yes (tables) | `data/*.json` | yes (`independent_check.py`) | yes | **SCOPED PASS** |
| C5 | yes (claim page) | `repro/src/rigorous/c5_median_three.py` | yes (tables) | `data/*.json` | yes (`independent_check.py`) | yes | **SCOPED PASS** |
| C6 | yes (claim page) | `repro/src/rigorous/c6_proper_learner.py` | yes (tables) | `data/*.json` | yes (`independent_check.py`) | yes | **SCOPED PASS** |

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ro5", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
