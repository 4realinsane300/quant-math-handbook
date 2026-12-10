"""Chapter 2 - Probability."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr

__all__ = ["bayes", "expected_value", "portfolio_variance_two", "binomial_prob", "gamblers_ruin"]


def bayes(prior: float, true_positive_rate: float, false_positive_rate: float) -> float:
    """Bayes' rule: P(H | signal) = P(signal | H) P(H) / P(signal).

    Example: how likely is a strategy real given that its backtest passed?"""
    evidence = true_positive_rate * prior + false_positive_rate * (1.0 - prior)
    return true_positive_rate * prior / evidence


def expected_value(outcomes, probs) -> float:
    """Expected value: E[X] = sum_i p_i x_i. Probabilities must sum to 1."""
    x, p = arr(outcomes), arr(probs)
    if not math.isclose(p.sum(), 1.0, abs_tol=1e-9):
        raise ValueError("probabilities must sum to 1")
    return float(p @ x)


def portfolio_variance_two(w1: float, sigma1: float, w2: float, sigma2: float, rho: float) -> float:
    """Variance of a sum: Var(w1 X + w2 Y) = w1^2 s1^2 + w2^2 s2^2 + 2 w1 w2 rho s1 s2."""
    return w1 * w1 * sigma1 * sigma1 + w2 * w2 * sigma2 * sigma2 + 2 * w1 * w2 * rho * sigma1 * sigma2


def binomial_prob(k: int, n: int, p: float) -> float:
    """Binomial: P(K = k) = C(n, k) p^k (1-p)^(n-k). E.g. k winning trades out of n."""
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def gamblers_ruin(capital: int, target: int, p_win: float) -> float:
    """Gambler's ruin: probability of losing everything before reaching `target` when each
    bet wins 1 unit with probability p and loses 1 with probability 1-p.

    P(ruin) = ((q/p)^i - (q/p)^N) / (1 - (q/p)^N),  or 1 - i/N when p = 0.5."""
    if not 0 < capital < target:
        raise ValueError("need 0 < capital < target")
    q = 1 - p_win
    if math.isclose(p_win, 0.5):
        return 1 - capital / target
    r = q / p_win
    return (r**capital - r**target) / (1 - r**target)
