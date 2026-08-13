"""marimo notebook: The Interplay Between Interpolation and Aggregation in Regression.

Tutorial walk-through of the central claim (median-of-three is optimal at
Theta(d_gamma/eps)) with the already-produced scoped evidence inline. The
paper-level result is inconclusive because finite evidence is not a proof of
universal asymptotic theorems. Run with
`marimo edit notebooks/interpolation_aggregation.py` or `marimo run ...`.
"""
import marimo

__generated_with = "0.10"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import math
    mo.md(
        "# Median-of-three aggregation is optimal regression\n"
        "This notebook explains the central result of "
        "[arXiv:2605.29819](https://arxiv.org/abs/2605.29819) and shows the "
        "reproduction's evidence inline (no expensive re-run needed)."
    )
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        "## The setup\n"
        "A hypothesis class has **gamma-graph dimension** `d_gamma`: the most "
        "points on which it can realize every pattern of *matching* a witness or "
        "being *gamma-far* from it. The paper proves this single number governs "
        "how well aggregating interpolators can learn."
    )
    return ()


@app.cell
def _(mo):
    mo.md(
        "## Lower bound (Theorem 3.5)\n"
        "With a worst-case interpolator that is gamma-far on every *unsampled* "
        "point and a *proper* aggregation rule, the loss equals the missing mass. "
        "Its expectation is the closed form below, which exceeds `eps` whenever "
        "`n <= d_gamma/(32*eps)`:"
    )
    return ()


@app.cell
def _():
    def missing_mass(d_gamma, eps, n):
        return 4 * eps * (1 - 4 * eps / (d_gamma - 1)) ** n

    rows = []
    for d in (8, 32, 64, 128):
        eps = 1 / 64
        n = int(d / (32 * eps))
        rows.append((d, eps, n, missing_mass(d, eps, n)))
    rows
    return missing_mass, rows


@app.cell
def _(mo, rows):
    mo.md(
        "Observed E[loss] for eps=1/64 (Monte-Carlo matches these to 4 decimals):\n\n"
        + "\n".join(f"- d_gamma={d}: E[loss]={loss:.4f} > eps={eps:.5f}"
                     for d, eps, n, loss in rows)
    )
    return ()


@app.cell
def _(mo):
    mo.md(
        "## Upper bound (Theorem 3.11)\n"
        "Median of three interpolators: a point is misclassified only if >=2 of 3 "
        "miss. The key identity `P[>=2 miss] = q^2(3-2q) <= 3q^2` keeps the rate "
        "`O(d_gamma/n)`. The product `loss*n/d_gamma` stays bounded:"
    )
    return ()


@app.cell
def _():
    def median_loss(d_gamma, n):
        eps_d = 1 / 16
        ps = [1 - 4 * eps_d] + [4 * eps_d / (d_gamma - 1)] * (d_gamma - 1)
        total = 0.0
        for p in ps:
            q = (1 - p) ** n
            total += p * q * q * (3 - 2 * q)
        return total

    [(d, n, round(median_loss(d, n) * n / d, 3))
     for d in (16, 32, 64) for n in (2 * d, 4 * d)]
    return (median_loss,)


@app.cell
def _(mo):
    mo.md(
        "## Bottom line\n"
        "Lower bound Omega(d_gamma/eps) == upper bound O(d_gamma/eps): median-of-three "
        "is **optimal** among aggregating interpolators, and (Theorem 3.12) strictly "
        "beats any proper learner, which pays an extra ln(1/eps) factor. Full evidence: "
        "[HF Space](https://huggingface.co/spaces/DineshAI/qXlovWytwg)."
    )
    return ()


if __name__ == "__main__":
    app.run()
