"""Chapter 4 - Statistics and testing: is the edge real?"""
from __future__ import annotations

import math

import numpy as np

from ._util import arr, norm_cdf, norm_ppf

__all__ = ["t_stat_mean", "sharpe_std_error", "bonferroni_threshold", "holm_reject", "deflated_sharpe", "min_track_record"]


def t_stat_mean(returns) -> float:
    """t-statistic of the mean: t = mean / (s / sqrt(n)). |t| > 2 is the usual bar, > 3 after data mining."""
    r = arr(returns)
    return float(r.mean() / (r.std(ddof=1) / math.sqrt(len(r))))


def sharpe_std_error(sharpe: float, n: int, skew: float = 0.0, kurt: float = 3.0) -> float:
    """Standard error of an estimated (per-period) Sharpe ratio (Lo 2002 / Mertens):
    SE = sqrt((1 - skew*SR + (kurt-1)/4 * SR^2) / (n - 1)). `kurt` is raw kurtosis (3 = normal)."""
    return math.sqrt((1 - skew * sharpe + (kurt - 1) / 4.0 * sharpe * sharpe) / (n - 1))


def bonferroni_threshold(alpha: float, n_tests: int) -> float:
    """Bonferroni: test each of m ideas at alpha / m to keep the chance of any false discovery below alpha."""
    return alpha / n_tests


def holm_reject(p_values, alpha: float = 0.05) -> np.ndarray:
    """Holm step-down: sort p-values, reject p_(k) while p_(k) <= alpha / (m - k + 1). Less strict than Bonferroni."""
    p = arr(p_values)
    order = np.argsort(p)
    m = len(p)
    reject = np.zeros(m, dtype=bool)
    for rank, i in enumerate(order):
        if p[i] <= alpha / (m - rank):
            reject[i] = True
        else:
            break
    return reject


def deflated_sharpe(sharpe: float, n: int, n_trials: int, var_trials: float, skew: float = 0.0, kurt: float = 3.0) -> float:
    """Deflated Sharpe ratio (Bailey & Lopez de Prado): probability that the true Sharpe is above zero after
    accounting for the best of `n_trials` tries. All Sharpes are per period.

    SR0 = sqrt(var_trials) * ((1-g) Z^-1(1 - 1/N) + g Z^-1(1 - 1/(N e))),  g = Euler-Mascheroni
    DSR = Phi((SR - SR0) * sqrt(n-1) / sqrt(1 - skew SR + (kurt-1)/4 SR^2))."""
    g = 0.5772156649015329
    sr0 = math.sqrt(var_trials) * ((1 - g) * norm_ppf(1 - 1.0 / n_trials) + g * norm_ppf(1 - 1.0 / (n_trials * math.e)))
    den = math.sqrt(1 - skew * sharpe + (kurt - 1) / 4.0 * sharpe * sharpe)
    return float(norm_cdf((sharpe - sr0) * math.sqrt(n - 1) / den))


def min_track_record(sharpe: float, target_sharpe: float = 0.0, confidence: float = 0.95, skew: float = 0.0, kurt: float = 3.0) -> float:
    """Minimum track record length: how many periods you need before a per-period Sharpe `sharpe`
    is significantly above `target_sharpe` at `confidence`.
    MinTRL = 1 + (1 - skew SR + (kurt-1)/4 SR^2) * (z / (SR - SR*))^2."""
    if sharpe <= target_sharpe:
        return math.inf
    z = norm_ppf(confidence)
    return 1 + (1 - skew * sharpe + (kurt - 1) / 4.0 * sharpe * sharpe) * (z / (sharpe - target_sharpe)) ** 2
