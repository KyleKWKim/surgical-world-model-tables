#!/usr/bin/env python3
"""Pass probability of the Gate 2 rule of Supplementary Table 6 (policy-ranking fidelity).

Usage:
    python3 scripts/gate2_power.py [replicates]

The rule: Spearman's rho between in-model and real-robot success, on every
task, must have a 95% interval whose lower bound is above zero. This script
reproduces the figures in the note to Supplementary Table 6.

Part A (analytic) takes each policy's success rate as known exactly and uses
the Fisher transform of rho with variance 1.06 / (n - 3) for n policies
(Fieller, Hartley and Pearson, Biometrika 44, 470-481, 1957).

Part B (simulation) adds the noise of a finite number of rollouts. Each policy
has a latent success probability on the robot and in the model; the two have
a population Spearman coefficient of 0.7 (normal scores, probit link, so that
success probabilities are spread evenly between `lo` and `hi`). Success is then
observed in k rollouts on each side, rho is computed from the observed rates
with average ranks for ties, and the same Fisher interval is applied. The rule
in the table asks for a bootstrap over policies and trials; the Fisher interval
stands in for it here, so the figures are those of one model and not exact.

Tasks are treated as independent, so the probability of passing four tasks is
the fourth power of the probability of passing one.

Requires NumPy. The random seed is fixed; the default is 40,000 replicates.
"""
import math
import sys

import numpy as np

RHO = 0.7          # population Spearman coefficient assumed in the rule
TASKS = 4          # tasks that must all pass
C = 1.06           # variance constant of the Fisher-transformed Spearman rho
Z975 = 1.959963984540054
SEED = 20261203


def phi(x):
    """Standard normal distribution function."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def per_task_pass(n, rho=RHO):
    """P(lower 95% bound of the Fisher interval > 0) for n policies, no rollout noise."""
    se = math.sqrt(C / (n - 3))
    return 1.0 - phi((Z975 * se - math.atanh(rho)) / se)


def smallest_n_single(rho=RHO):
    """Smallest n at which an observed coefficient of rho has a lower bound above zero."""
    n = 4
    while math.atanh(rho) - Z975 * math.sqrt(C / (n - 3)) <= 0:
        n += 1
    return n


def np_phi(x):
    """Vectorized normal distribution function (Abramowitz and Stegun 7.1.26, error < 1.5e-7)."""
    z = np.abs(x) / math.sqrt(2.0)
    t = 1.0 / (1.0 + 0.3275911 * z)
    poly = t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))))
    erf = 1.0 - poly * np.exp(-z * z)
    return 0.5 * (1.0 + np.sign(x) * erf)


def average_ranks(a, chunk=4000):
    """Ranks along the last axis, ties given their average rank."""
    out = np.empty(a.shape, dtype=float)
    for s in range(0, a.shape[0], chunk):
        b = a[s:s + chunk]
        less = (b[:, None, :] < b[:, :, None]).sum(-1)
        equal = (b[:, None, :] == b[:, :, None]).sum(-1)
        out[s:s + chunk] = less + (equal + 1) / 2.0
    return out


def spearman(x, y):
    rx, ry = average_ranks(x), average_ranks(y)
    rx -= rx.mean(-1, keepdims=True)
    ry -= ry.mean(-1, keepdims=True)
    den = np.sqrt((rx ** 2).sum(-1) * (ry ** 2).sum(-1))
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (rx * ry).sum(-1) / den
    return np.where(den > 0, r, 0.0)   # all rates tied: counted as zero, which fails


def simulate(rng, n, k, reps, lo=0.0, hi=1.0):
    """Mean observed rho and per-task pass probability for n policies and k rollouts (None: exact rates)."""
    r_normal = 2.0 * math.sin(math.pi * RHO / 6.0)   # Pearson of normal scores that gives Spearman RHO
    z_real = rng.standard_normal((reps, n))
    z_model = r_normal * z_real + math.sqrt(1.0 - r_normal ** 2) * rng.standard_normal((reps, n))
    p_real = lo + (hi - lo) * np_phi(z_real)
    p_model = lo + (hi - lo) * np_phi(z_model)
    if k is None:
        x, y = p_model, p_real
    else:
        x, y = rng.binomial(k, p_model) / k, rng.binomial(k, p_real) / k
    r = np.clip(spearman(x, y), -0.999999, 0.999999)
    passed = np.arctanh(r) - Z975 * math.sqrt(C / (n - 3)) > 0
    return float(r.mean()), float(passed.mean())


def main():
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
    rng = np.random.default_rng(SEED)

    print("A. Success rates known exactly (Fisher interval, variance 1.06/(n-3))")
    print(f"   smallest n at which an observed rho of {RHO} has a lower bound above zero: {smallest_n_single()}")
    for n in (10, 20, 21, 22):
        p = per_task_pass(n)
        print(f"   n = {n:2d}: one task {p:.3f}, {TASKS} independent tasks {p ** TASKS:.3f}")
    for rho in (0.3, 0.5):
        print(f"   n = 21, true rho {rho}: {TASKS} independent tasks {per_task_pass(21, rho) ** TASKS:.3f}")

    print(f"\nB. Latent Spearman {RHO}, success rates spread evenly on 0-1, k rollouts per policy on each side ({reps} replicates)")
    for k in (None, 50, 20, 10):
        label = "exact" if k is None else f"{k:5d}"
        cells = []
        for n in (10, 21, 30, 40):
            mean_r, p = simulate(rng, n, k, reps)
            cells.append(f"n={n}: {p ** TASKS:.2f} (mean rho {mean_r:.2f})")
        print(f"   k = {label}: " + "; ".join(cells))

    print(f"\n   smallest n at which {TASKS} tasks pass with probability >= 0.8")
    for k in (50, 20, 10):
        for n in range(21, 61):
            p4 = simulate(rng, n, k, reps)[1] ** TASKS
            if p4 >= 0.8:
                print(f"   k = {k:2d}: n = {n} ({p4:.3f}); real-robot rollouts over {TASKS} tasks: {n * TASKS * k}")
                break

    print("\n   success rates confined to 0.3-0.8, k = 10")
    print("   " + "; ".join(f"n={n}: {simulate(rng, n, 10, reps, 0.3, 0.8)[1] ** TASKS:.2f}" for n in (21, 40, 60)))


if __name__ == "__main__":
    main()
