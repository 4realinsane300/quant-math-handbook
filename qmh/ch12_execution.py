"""Chapter 12 - Execution and microstructure."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr

__all__ = ["vwap", "twap_schedule", "sqrt_impact", "almgren_chriss_schedule", "roll_spread"]


def vwap(prices, volumes) -> float:
    """Volume-weighted average price: sum p_i v_i / sum v_i. The benchmark most execution desks are judged on."""
    p, v = arr(prices), arr(volumes)
    return float((p * v).sum() / v.sum())


def twap_schedule(total_qty: float, n_slices: int) -> np.ndarray:
    """TWAP: split an order into equal child orders over time: q_i = Q / n."""
    return np.full(n_slices, total_qty / n_slices)


def sqrt_impact(qty: float, adv: float, daily_vol: float, y: float = 1.0) -> float:
    """Square-root market impact law: cost / price ~ Y sigma_daily sqrt(Q / ADV). Doubling size costs ~41% more per share, not 100%."""
    return y * daily_vol * math.sqrt(qty / adv)


def almgren_chriss_schedule(total_qty: float, n_slices: int, kappa: float) -> np.ndarray:
    """Almgren-Chriss optimal liquidation: holdings x_j = X sinh(kappa (T - t_j)) / sinh(kappa T).
    kappa -> 0 gives TWAP; a larger kappa (more risk aversion or volatility) front-loads the selling.
    Returns the quantity traded in each slice."""
    if kappa <= 0:
        return twap_schedule(total_qty, n_slices)
    t = np.arange(n_slices + 1)
    x = total_qty * np.sinh(kappa * (n_slices - t)) / np.sinh(kappa * n_slices)
    return -np.diff(x)


def roll_spread(prices) -> float:
    """Roll (1984) effective spread from trade prices: s = 2 sqrt(-Cov(dP_t, dP_{t-1})). Returns 0 if the covariance is positive."""
    dp = np.diff(arr(prices))
    c = np.cov(dp[1:], dp[:-1], ddof=1)[0, 1]
    return float(2 * math.sqrt(-c)) if c < 0 else 0.0
