"""Chapter 5 - Regression and factors."""
from __future__ import annotations

import numpy as np

from ._util import arr

__all__ = ["ols_alpha_beta", "r_squared", "capm_expected_return", "information_ratio", "factor_exposures"]


def ols_alpha_beta(asset_returns, market_returns) -> tuple[float, float]:
    """Simple OLS: r_a = alpha + beta r_m + e,  beta = Cov(r_a, r_m) / Var(r_m),  alpha = mean(r_a) - beta mean(r_m)."""
    a, m = arr(asset_returns), arr(market_returns)
    beta = float(np.cov(a, m, ddof=1)[0, 1] / np.var(m, ddof=1))
    return float(a.mean() - beta * m.mean()), beta


def r_squared(y, y_hat) -> float:
    """R^2 = 1 - SS_res / SS_tot: the share of variance the model explains."""
    y, f = arr(y), arr(y_hat)
    return float(1 - ((y - f) ** 2).sum() / ((y - y.mean()) ** 2).sum())


def capm_expected_return(rf: float, beta: float, market_return: float) -> float:
    """CAPM: E[r] = rf + beta (E[r_m] - rf)."""
    return rf + beta * (market_return - rf)


def information_ratio(portfolio_returns, benchmark_returns, periods_per_year: int = 252) -> float:
    """Information ratio = annualised active return / tracking error, where active = portfolio - benchmark."""
    act = arr(portfolio_returns) - arr(benchmark_returns)
    te = act.std(ddof=1)
    return 0.0 if te == 0 else float(act.mean() / te * np.sqrt(periods_per_year))


def factor_exposures(asset_returns, factor_returns) -> np.ndarray:
    """Multi-factor OLS: r = a + sum_k b_k f_k + e. Returns [a, b_1, ..., b_K] via the normal equations
    b = (X'X)^-1 X'y (solved with least squares for stability)."""
    y = arr(asset_returns)
    F = arr(factor_returns)
    if F.ndim == 1:
        F = F[:, None]
    X = np.column_stack([np.ones(len(y)), F])
    return np.linalg.lstsq(X, y, rcond=None)[0]
