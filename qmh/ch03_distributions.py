"""Chapter 3 - Distributions and fat tails."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr, norm_cdf, norm_ppf

__all__ = ["normal_prob_below", "z_for_confidence", "skewness", "excess_kurtosis", "jarque_bera", "lognormal_price_quantile"]


def normal_prob_below(x: float, mu: float = 0.0, sigma: float = 1.0) -> float:
    """Normal CDF: P(X < x) = Phi((x - mu) / sigma)."""
    return float(norm_cdf((x - mu) / sigma))


def z_for_confidence(confidence: float) -> float:
    """Normal quantile: z such that P(Z < z) = confidence (1.645 for 95%, 2.326 for 99%)."""
    return float(norm_ppf(confidence))


def skewness(x) -> float:
    """Skewness: E[(X - mu)^3] / sigma^3. Negative = long left tail (crash risk)."""
    x = arr(x)
    d = x - x.mean()
    return float((d**3).mean() / (d**2).mean() ** 1.5)


def excess_kurtosis(x) -> float:
    """Excess kurtosis: E[(X - mu)^4] / sigma^4 - 3. Zero for a normal, positive = fat tails."""
    x = arr(x)
    d = x - x.mean()
    return float((d**4).mean() / (d**2).mean() ** 2 - 3.0)


def jarque_bera(x) -> tuple[float, float]:
    """Jarque-Bera normality test: JB = n/6 (S^2 + K^2/4), chi-square with 2 dof.

    Returns (JB, p-value). The p-value of a chi-square(2) is exp(-JB/2)."""
    x = arr(x)
    n = len(x)
    s, k = skewness(x), excess_kurtosis(x)
    jb = n / 6.0 * (s * s + k * k / 4.0)
    return float(jb), float(math.exp(-jb / 2.0))


def lognormal_price_quantile(s0: float, mu: float, sigma: float, t: float, q: float) -> float:
    """Lognormal price: ln S_T ~ N(ln S0 + (mu - sigma^2/2) t, sigma^2 t). Returns the q-quantile of S_T."""
    return float(s0 * math.exp((mu - 0.5 * sigma * sigma) * t + sigma * math.sqrt(t) * norm_ppf(q)))
