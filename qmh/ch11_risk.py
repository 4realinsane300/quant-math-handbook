"""Chapter 11 - Risk and position sizing."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr, norm_pdf, norm_ppf

__all__ = ["var_parametric", "var_historical", "cvar_historical", "cvar_parametric", "max_drawdown", "kelly_binary", "kelly_continuous"]


def var_parametric(value: float, mu: float, sigma: float, confidence: float = 0.99, horizon: float = 1.0) -> float:
    """Normal (parametric) Value at Risk: VaR = V (z_c sigma sqrt(h) - mu h). Loss you exceed only (1-c) of the time."""
    return float(value * (norm_ppf(confidence) * sigma * math.sqrt(horizon) - mu * horizon))


def var_historical(returns, confidence: float = 0.99, value: float = 1.0) -> float:
    """Historical VaR: minus the (1-c) quantile of past returns, times the position value."""
    return float(-np.quantile(arr(returns), 1 - confidence) * value)


def cvar_historical(returns, confidence: float = 0.99, value: float = 1.0) -> float:
    """Expected shortfall (CVaR): the average loss on the days worse than VaR."""
    r = arr(returns)
    cut = np.quantile(r, 1 - confidence)
    return float(-r[r <= cut].mean() * value)


def cvar_parametric(value: float, sigma: float, confidence: float = 0.99) -> float:
    """Normal expected shortfall (zero mean): ES = V sigma phi(z_c) / (1 - c)."""
    return float(value * sigma * norm_pdf(norm_ppf(confidence)) / (1 - confidence))


def max_drawdown(equity) -> float:
    """Maximum drawdown: min_t (V_t / max_{s<=t} V_s - 1)."""
    e = arr(equity)
    return float((e / np.maximum.accumulate(e) - 1).min())


def kelly_binary(p_win: float, win: float, loss: float = 1.0) -> float:
    """Kelly for a bet that wins `win` per unit with probability p and loses `loss` otherwise:
    f* = p / loss - (1 - p) / win. Negative means don't bet."""
    return p_win / loss - (1 - p_win) / win


def kelly_continuous(mu: float, sigma: float, rf: float = 0.0) -> float:
    """Continuous-time Kelly leverage: f* = (mu - rf) / sigma^2."""
    return (mu - rf) / (sigma * sigma)
