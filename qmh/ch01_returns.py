"""Chapter 1 - Returns and compounding."""
from __future__ import annotations

import math

import numpy as np

from ._util import arr

__all__ = ["simple_return", "log_return", "cagr", "volatility_drag", "annualize_vol", "annualize_sharpe", "leveraged_etf_value"]


def simple_return(p0: float, p1: float) -> float:
    """Simple return: R = P1 / P0 - 1."""
    return p1 / p0 - 1.0


def log_return(p0: float, p1: float) -> float:
    """Log return: r = ln(P1 / P0). Log returns add up over time; simple returns do not."""
    return math.log(p1 / p0)


def cagr(start_value: float, end_value: float, years: float) -> float:
    """Compound annual growth rate: (V_end / V_start)^(1/years) - 1."""
    return (end_value / start_value) ** (1.0 / years) - 1.0


def volatility_drag(mean_return: float, vol: float) -> float:
    """Volatility drag: geometric mean ~ arithmetic mean - sigma^2 / 2.

    Returns the approximate geometric (compound) growth rate."""
    return mean_return - 0.5 * vol * vol


def annualize_vol(periodic_vol: float, periods_per_year: int = 252) -> float:
    """Square-root-of-time rule: sigma_annual = sigma_period * sqrt(N). Assumes independent returns."""
    return periodic_vol * math.sqrt(periods_per_year)


def annualize_sharpe(periodic_sharpe: float, periods_per_year: int = 252) -> float:
    """Annualised Sharpe = periodic Sharpe * sqrt(N)."""
    return periodic_sharpe * math.sqrt(periods_per_year)


def leveraged_etf_value(daily_returns, leverage: float = 2.0, start: float = 1.0) -> np.ndarray:
    """Daily-reset leveraged ETF: V_t = V_{t-1} * (1 + L * r_t).

    Over many days the value tracks exp(L*mu - L^2 sigma^2 / 2) per period, so in a choppy
    market a 2x fund can lose money even when the index ends flat."""
    r = arr(daily_returns)
    return start * np.cumprod(1.0 + leverage * r)
