# Status

- **Scoped result:** 6/6 claim contracts pass: 30 symbolic/exhaustive checks,
  39 Monte-Carlo corroboration configurations, an independent raw-output
  checker, and regression tests.
- **Paper-level result:** INCONCLUSIVE. The paper's claims are universal
  asymptotic theorems; finite constructions and symbolic proof-algebra checks
  are not a foundational proof formalization.
- **Pinned source:** `source/arxiv-2605.29819.tar`, SHA-256
  `6e752d4e47e65b1c37a3dc6f25c31de059ae4de6d83d40397846ff850fe25aec`.
- **Primary entrypoint:** `repro/src/verify_all.py`; the publication gate runs
  it through `repro/src/run_publication_gate.py` and records the explicit
  boundary in `outputs/publication_gate.json`.
- **Claim producers:** C1–C6 are implemented in
  `repro/src/rigorous/c1_gamma_graph.py` through
  `repro/src/rigorous/c6_proper_learner.py`; finite corroboration is in
  `repro/src/monte_carlo.py`; independent checks are in
  `repro/src/independent_check.py`.
- **Historical evaluator record:** the prior toy state was judged `6/12`; no
  new judge score is claimed.
- **Branches:** `orx/rigorous-symbolic-verification` is integrated into
  `main`; both historical branch roles are documented in
  [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md), and final publication keeps `main`
  only.
