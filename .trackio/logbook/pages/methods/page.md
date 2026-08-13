# Methods

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_m1", "created_at": "2026-07-24T16:00:00+00:00", "title": "Constructions"}
-->
Hypothesis classes re-implemented from the LaTeX proof text (source/2.1-2.4, 1.1):

- **H^{gamma,d}** (Thm 3.8): h_A(i)=0 if i in A (|A|=d), unique gamma_A in (gamma,1] else.
- **split-space class** (Thm 3.10/3.12): h_{k,A} on X=union{(k,x)}.
- **gamma-shattered set** (Thm 3.5): witness all-zero; all 2^d patterns realizable.

Exhaustive gamma-graph dim and gamma-OIG dim computed by brute force over all subsets and the one-inclusion graph orientation.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_m2", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic derivation"}
-->
SymPy verifies each inequality over the full domain; mpmath (50-digit) interval arithmetic for the transcendental steps. Key results: the Markov chain gives loss >= eps (C2) and >= 2eps (C3); the coupon-collector expectation (k-d)ln((k-d)/(d+2)) exceeds n=(d/32eps)ln(1/(64e eps)) (C6); the median identity q^2(3-2q)<=3q^2 and sum i^2/2^i=6 give O(d_g/n) (C5).

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_m3", "created_at": "2026-07-24T16:00:00+00:00", "title": "Monte-Carlo"}
-->
Worst-case interpolators + hard distributions implemented exactly and swept over (d_gamma, eps, n). Missing-value evasion is sampled exactly via the hypergeometric distribution (faithful: unseen support values are a uniform random subset). 99% CIs from 1500-8000 trials per config.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_m4", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
