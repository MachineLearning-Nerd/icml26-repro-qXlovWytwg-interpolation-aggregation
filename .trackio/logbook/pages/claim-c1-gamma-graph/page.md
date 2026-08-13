# Claim C1 — Gamma-graph dimension

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c10", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Definition 3.1/3.2: d_gamma is the largest d such that some d-point sequence is gamma-graph shattered (Def 3.1) with a witness h. It characterizes aggregation sample complexity.

**Source anchors:** Definitions 3.1/3.2 in `source/0.1.summaryofresults.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c11", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] gamma_graph_dim_equals_d(d=2)**: constructed H^(0.4,2) has gamma-graph dim 2 (want 2)
- **[PASS] gamma_graph_dim_equals_d(d=3)**: constructed H^(0.4,3) has gamma-graph dim 3 (want 3)
- **[PASS] gamma_graph_dim_equals_d(d=4)**: constructed H^(0.4,4) has gamma-graph dim 4 (want 4)
- **[PASS] all_2^d_patterns_realisable**: witness all-zero on 4 pts realises all 2^4 patterns
- **[PASS] no_(d+1)_set_shattered**: gamma-graph dim stays 4 when searching up to d+1=5


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c13", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **None**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c14", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A non-shattered class (e.g. all-equal values) gives gamma-graph dim 0, not d.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c15", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C1 — Gamma-graph dimension

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c10", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Definition 3.1/3.2: d_gamma is the largest d such that some d-point sequence is gamma-graph shattered (Def 3.1) with a witness h. It characterizes aggregation sample complexity.

**Source anchors:** Definitions 3.1/3.2 in `source/0.1.summaryofresults.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c11", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] gamma_graph_dim_equals_d(d=2)**: constructed H^(0.4,2) has gamma-graph dim 2 (want 2)
- **[PASS] gamma_graph_dim_equals_d(d=3)**: constructed H^(0.4,3) has gamma-graph dim 3 (want 3)
- **[PASS] gamma_graph_dim_equals_d(d=4)**: constructed H^(0.4,4) has gamma-graph dim 4 (want 4)
- **[PASS] all_2^d_patterns_realisable**: witness all-zero on 4 pts realises all 2^4 patterns
- **[PASS] no_(d+1)_set_shattered**: gamma-graph dim stays 4 when searching up to d+1=5


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c13", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **None**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c14", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A non-shattered class (e.g. all-equal values) gives gamma-graph dim 0, not d.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c15", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C1 — Gamma-graph dimension

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c10", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Definition 3.1/3.2: d_gamma is the largest d such that some d-point sequence is gamma-graph shattered (Def 3.1) with a witness h. It characterizes aggregation sample complexity.

**Source anchors:** Definitions 3.1/3.2 in `source/0.1.summaryofresults.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c11", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] gamma_graph_dim_equals_d(d=2)**: constructed H^(0.4,2) has gamma-graph dim 2 (want 2)
- **[PASS] gamma_graph_dim_equals_d(d=3)**: constructed H^(0.4,3) has gamma-graph dim 3 (want 3)
- **[PASS] gamma_graph_dim_equals_d(d=4)**: constructed H^(0.4,4) has gamma-graph dim 4 (want 4)
- **[PASS] all_2^d_patterns_realisable**: witness all-zero on 4 pts realises all 2^4 patterns
- **[PASS] no_(d+1)_set_shattered**: gamma-graph dim stays 4 when searching up to d+1=5


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c13", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **None**

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c14", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A non-shattered class (e.g. all-equal values) gives gamma-graph dim 0, not d.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c15", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C1 — Gamma-graph dimension

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c10", "created_at": "2026-07-24T16:00:00+00:00", "title": "Exact claim and assumptions"}
-->
Definition 3.1/3.2: d_gamma is the largest d such that some d-point sequence is gamma-graph shattered (Def 3.1) with a witness h. It characterizes aggregation sample complexity.

**Source anchors:** Definitions 3.1/3.2 in `source/0.1.summaryofresults.tex`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c11", "created_at": "2026-07-24T16:00:00+00:00", "title": "Symbolic / exhaustive verification"}
-->
Independent symbolic/exhaustive checks (SymPy + mpmath + brute-force):

- **[PASS] gamma_graph_dim_equals_d(d=2)**: constructed H^(0.4,2) has gamma-graph dim 2 (want 2)
- **[PASS] gamma_graph_dim_equals_d(d=3)**: constructed H^(0.4,3) has gamma-graph dim 3 (want 3)
- **[PASS] gamma_graph_dim_equals_d(d=4)**: constructed H^(0.4,4) has gamma-graph dim 4 (want 4)
- **[PASS] all_2^d_patterns_realisable**: witness all-zero on 4 pts realises all 2^4 patterns
- **[PASS] no_(d+1)_set_shattered**: gamma-graph dim stays 4 when searching up to d+1=5


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c13", "created_at": "2026-07-24T16:00:00+00:00", "title": "Independent checker"}
-->
passed = **None** — None

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c14", "created_at": "2026-07-24T16:00:00+00:00", "title": "Negative control"}
-->
A non-shattered class (e.g. all-equal values) gives gamma-graph dim 0, not d.

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c15", "created_at": "2026-07-24T16:00:00+00:00", "title": "Historical rejected baseline"}
-->
The rigorous verification above SUPERSEDES the earlier single-point finite-certificate check. The original judged content (revision `e9f76d6`) is preserved verbatim below and at that immutable HF revision:

# Claim C1 — Gamma graph


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_15aca90dcfa7", "created_at": "2026-07-22T12:14:58+00:00", "title": "Definition enumeration"}
-->
All 32 bit patterns for a five-point witness class satisfy the gamma-shattering definition; a sixth coordinate is unavailable.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c16", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`



---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c16", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c16", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c16", "created_at": "2026-07-24T16:00:00+00:00", "title": "Provenance"}
-->
**Fixed command:** `uv sync --frozen && uv run python repro/src/run_publication_gate.py`

**Git ref:** `main (see the repository's current commit)`

**Seed:** 20260724  |  **Compute:** 1 CPU core (local), single-threaded numpy/sympy  |  **Runtime:** 30.4s

**Raw data:** `data/rigorous_verification.json`, `data/monte_carlo_results.json`, `data/independent_check.json`
