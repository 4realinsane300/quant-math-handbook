"""Chapter 6 - Portfolios and linear algebra."""
from __future__ import annotations

import numpy as np

from ._util import arr

__all__ = ["portfolio_vol", "min_variance_weights", "tangency_weights", "risk_contributions", "pca_explained"]


def portfolio_vol(weights, cov) -> float:
    """Portfolio volatility: sigma_p = sqrt(w' Sigma w)."""
    w, S = arr(weights), arr(cov)
    return float(np.sqrt(w @ S @ w))


def min_variance_weights(cov) -> np.ndarray:
    """Global minimum-variance portfolio: w = Sigma^-1 1 / (1' Sigma^-1 1). Needs no return forecasts."""
    S = arr(cov)
    x = np.linalg.solve(S, np.ones(len(S)))
    return x / x.sum()


def tangency_weights(mu, cov, rf: float = 0.0) -> np.ndarray:
    """Maximum-Sharpe (tangency) portfolio: w ~ Sigma^-1 (mu - rf), normalised to sum to 1."""
    S = arr(cov)
    x = np.linalg.solve(S, arr(mu) - rf)
    return x / x.sum()


def risk_contributions(weights, cov) -> np.ndarray:
    """Risk contribution of each asset: RC_i = w_i (Sigma w)_i / sigma_p. They add up to sigma_p.
    Risk parity sets all RC_i equal."""
    w, S = arr(weights), arr(cov)
    sp = np.sqrt(w @ S @ w)
    return w * (S @ w) / sp


def pca_explained(returns, k: int = 1) -> float:
    """PCA: share of total variance explained by the first k eigenvalues of the covariance matrix.
    In stocks the first component (the market) usually explains 30-50%."""
    R = arr(returns)
    ev = np.sort(np.linalg.eigvalsh(np.cov(R, rowvar=False)))[::-1]
    return float(ev[:k].sum() / ev.sum())
