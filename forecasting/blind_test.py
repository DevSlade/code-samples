# Copyright (c) 2026 James Stewart (LogicalCapybara). All rights reserved. See LICENSE.
"""Test a forecast on seasons it has never seen. A sample from my data forecasting platform.

The answers for the test year are taken out of the data before any maths happens. They go into a separate answer key
that is only opened once every prediction is written down.
"""
import math


def seal(records, year):
    """(what the model may see, answer key). Later years are dropped and the test year's scores are blanked."""
    seen, key = [], {}
    for r in records:
        if r["season"] > year:
            continue
        if r["season"] == year:
            key[r["id"]] = (r["home_score"], r["away_score"])
            r = {**r, "home_score": None, "away_score": None}
        seen.append(r)
    return seen, key


def solve(X, y, ridge=1e-6):
    """Least squares by the normal equations (a handful of columns)."""
    n = len(X[0])
    A = [[sum(r[i] * r[j] for r in X) + (ridge if i == j else 0) for j in range(n)] + [sum(r[i] * t for r, t in zip(X, y))]
         for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        for r in range(n):
            if r != i and A[i][i]:
                f = A[r][i] / A[i][i]
                A[r] = [a - f * b for a, b in zip(A[r], A[i])]
    return [A[i][n] / A[i][i] if A[i][i] else 0.0 for i in range(n)]


def log_loss(chances, results):
    """Average penalty for each forecast. Being confident and wrong costs the most."""
    total = 0.0
    for p, won in zip(chances, results, strict=True):
        p = min(max(p, 1e-6), 1 - 1e-6)
        total -= math.log(p if won else 1 - p)
    return total / len(results)


def skill(model, naive, benchmark, results):
    """0 = no better than the naive guess, 100 = as good as the benchmark."""
    base = log_loss(naive, results)
    return 100 * (base - log_loss(model, results)) / (base - log_loss(benchmark, results))
