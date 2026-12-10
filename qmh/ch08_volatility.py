"""Chapter 8 - Volatility models."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr

__all__ = ["realized_vol", "ewma_vol", "garch_forecast", "garch_long_run_vol", "parkinson_vol"]


def realized_vol(returns, periods_per_year: int = 252) -> float:
    """Realised volatility: sqrt(N / n * sum r_t^2) (zero-mean convention used by option traders)."""
    r = arr(returns)
    return float(math.sqrt(periods_per_year * (r * r).mean()))


def ewma_vol(returns, lam: float = 0.94) -> np.ndarray:
    """EWMA (RiskMetrics) variance: s2_t = lam s2_{t-1} + (1 - lam) r_{t-1}^2. Returns per-period vol each bar."""
    r = arr(returns)
    s2 = np.empty_like(r)
    s2[0] = r[: min(20, len(r))].var() if len(r) > 1 else r[0] ** 2
    for t in range(1, len(r)):
        s2[t] = lam * s2[t - 1] + (1 - lam) * r[t - 1] ** 2
    return np.sqrt(s2)


def garch_long_run_vol(omega: float, alpha: float, beta: float) -> float:
    """GARCH(1,1) long-run variance: omega / (1 - alpha - beta). Returns the per-period long-run vol."""
    if alpha + beta >= 1:
        raise ValueError("alpha + beta must be < 1 for a finite long-run variance")
    return math.sqrt(omega / (1 - alpha - beta))


def garch_forecast(omega: float, alpha: float, beta: float, last_var: float, last_ret: float, horizon: int = 1) -> float:
    """GARCH(1,1): s2_{t+1} = omega + alpha r_t^2 + beta s2_t; h steps ahead the forecast decays to the
    long-run variance at rate (alpha + beta): s2_{t+h} = VL + (alpha+beta)^(h-1) (s2_{t+1} - VL).
    Returns the per-period variance forecast."""
    nxt = omega + alpha * last_ret**2 + beta * last_var
    vl = omega / (1 - alpha - beta)
    return float(vl + (alpha + beta) ** (horizon - 1) * (nxt - vl))


def parkinson_vol(high, low, periods_per_year: int = 252) -> float:
    """Parkinson range estimator: sigma^2 = 1 / (4 ln 2) * mean(ln(H/L)^2). About 5x more efficient than close-to-close."""
    h, l = arr(high), arr(low)
    return float(math.sqrt(periods_per_year * (np.log(h / l) ** 2).mean() / (4 * math.log(2))))
