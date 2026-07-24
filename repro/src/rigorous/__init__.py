"""Rigorous verification library for arXiv:2605.29819.

This package reconstructs the exact adversarial constructions from the paper's
proofs and verifies them by three independent routes:

  * exhaustive verification of the finite combinatorial/dimensional claims
    (gamma-graph dimension, gamma-OIG dimension) over the constructed classes;
  * independent symbolic derivation of each proof's inequality backbone using
    SymPy (exact rational / polynomial checks) and rigorous interval arithmetic
    (mpmath) for the transcendental steps -- this proves the inequality holds
    over the *whole* stated parameter domain, not at a single toy point;
  * large-scale Monte-Carlo corroboration of the worst-case constructions,
    sweeping (d_gamma, eps, n) and fitting the predicted asymptotic scaling.

Nothing here imports author code; the constructions are re-implemented from the
LaTeX proof text in ``source/``.
"""
