"""Chapter 7 - Time series."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr

__all__ = ["autocorrelation", "ar1_half_life", "adf_stat", "variance_ratio", "hurst_exponent"]


def autocorrelation(x, lag: int = 1) -> float:
    """Autocorrelation at a lag: rho_k = Cov(x_t, x_{t-k}) / Var(x). Positive in returns = momentum, negative = reversal."""
    x = arr(x)
    d = x - x.mean()
    return float((d[lag:] * d[:-lag]).sum() / (d * d).sum())


def ar1_half_life(x) -> float:
    """Fit x_t = c + phi x_{t-1} + e and return the half-life of shocks: ln(0.5) / ln(phi)."""
    x = arr(x)
    X = np.column_stack([np.ones(len(x) - 1), x[:-1]])
    phi = np.linalg.lstsq(X, x[1:], rcond=None)[0][1]
    return math.inf if not 0 < phi < 1 else float(math.log(0.5) / math.log(phi))


def adf_stat(x) -> float:
    """Dickey-Fuller t-statistic (no lags): regress dx_t on [1, x_{t-1}] and return t of the slope.
    Below about -2.86 (5%, with constant) rejects a unit root, i.e. the series mean-reverts."""
    x = arr(x)
    dx, xl = np.diff(x), x[:-1]
    A = np.column_stack([np.ones_like(xl), xl])
    coef = np.linalg.lstsq(A, dx, rcond=None)[0]
    e = dx - A @ coef
    s2 = e @ e / (len(dx) - 2)
    se = math.sqrt(s2 * np.linalg.inv(A.T @ A)[1, 1])
    return float(coef[1] / se)


def variance_ratio(prices, q: int = 5) -> float:
    """Lo-MacKinlay variance ratio: VR(q) = Var(q-period log return) / (q Var(1-period)).
    1 = random walk, > 1 = trending, < 1 = mean reverting."""
    lp = np.log(arr(prices))
    r1 = np.diff(lp)
    rq = lp[q:] - lp[:-q]
    return float(rq.var(ddof=1) / (q * r1.var(ddof=1)))


def hurst_exponent(prices, max_lag: int = 50) -> float:
    """Hurst exponent from the scaling of lagged differences: std(x_{t+l} - x_t) ~ l^H.
    H = 0.5 random walk, > 0.5 trending, < 0.5 mean reverting."""
    lp = np.log(arr(prices))
    lags = np.arange(2, max_lag)
    tau = [np.std(lp[l:] - lp[:-l]) for l in lags]
    return float(np.polyfit(np.log(lags), np.log(tau), 1)[0])
