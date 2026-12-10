"""Chapter 9 - Stochastic calculus."""
from __future__ import annotations

import math

import numpy as np

from ._util import norm_cdf

__all__ = ["gbm_expected_price", "gbm_median_price", "ito_log_drift", "barrier_hit_prob", "monte_carlo_call"]


def gbm_expected_price(s0: float, mu: float, t: float) -> float:
    """Geometric Brownian motion dS = mu S dt + sigma S dW has E[S_t] = S0 e^{mu t}."""
    return s0 * math.exp(mu * t)


def gbm_median_price(s0: float, mu: float, sigma: float, t: float) -> float:
    """The median of S_t is S0 e^{(mu - sigma^2/2) t}: below the mean, so most paths end below average."""
    return s0 * math.exp((mu - 0.5 * sigma * sigma) * t)


def ito_log_drift(mu: float, sigma: float) -> float:
    """Ito's lemma on ln S for GBM: d ln S = (mu - sigma^2 / 2) dt + sigma dW. Returns the log drift."""
    return mu - 0.5 * sigma * sigma


def barrier_hit_prob(s0: float, barrier: float, mu: float, sigma: float, t: float) -> float:
    """Probability that GBM touches an upper barrier B > S0 before t (reflection principle with drift):
    nu = mu - sigma^2/2, b = ln(B/S0):  P = Phi((-b + nu t)/(sigma sqrt t)) + e^{2 nu b / sigma^2} Phi((-b - nu t)/(sigma sqrt t))."""
    if barrier <= s0:
        return 1.0
    nu = mu - 0.5 * sigma * sigma
    b = math.log(barrier / s0)
    st = sigma * math.sqrt(t)
    return float(norm_cdf((-b + nu * t) / st) + math.exp(2 * nu * b / sigma**2) * norm_cdf((-b - nu * t) / st))


def monte_carlo_call(s0: float, k: float, r: float, sigma: float, t: float, n_paths: int = 200_000, seed: int = 0) -> tuple[float, float]:
    """Monte Carlo price of a European call under risk-neutral GBM, with antithetic variates.
    Returns (price, standard error)."""
    rng = np.random.default_rng(seed)
    z = rng.standard_normal(n_paths // 2)
    z = np.concatenate([z, -z])
    st = s0 * np.exp((r - 0.5 * sigma * sigma) * t + sigma * math.sqrt(t) * z)
    pay = np.exp(-r * t) * np.maximum(st - k, 0.0)
    pair = 0.5 * (pay[: n_paths // 2] + pay[n_paths // 2 :])
    return float(pay.mean()), float(pair.std(ddof=1) / math.sqrt(len(pair)))
