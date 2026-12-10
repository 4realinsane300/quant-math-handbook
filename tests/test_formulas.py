"""Known-value and property tests for every function in qmh."""
import math

import numpy as np
import pytest

import qmh

rng = np.random.default_rng(42)
close = lambda a, b, tol=1e-6: math.isclose(a, b, rel_tol=tol, abs_tol=tol)


# ------------------------------------------------------------------ util
@pytest.mark.parametrize("p,z", [(0.5, 0.0), (0.975, 1.959964), (0.99, 2.326348), (0.01, -2.326348), (0.001, -3.090232)])
def test_norm_ppf(p, z):
    assert close(qmh.norm_ppf(p), z, 1e-5)


def test_norm_cdf_ppf_roundtrip():
    for p in np.linspace(0.001, 0.999, 25):
        assert close(float(qmh.norm_cdf(qmh.norm_ppf(p))), p, 1e-8)


# ------------------------------------------------------------------ 1 returns
def test_simple_and_log_returns():
    assert close(qmh.simple_return(100, 110), 0.1)
    assert close(qmh.log_return(100, 50) + qmh.log_return(50, 100), 0.0)


def test_cagr():
    assert close(qmh.cagr(100, 200, 1), 1.0)
    assert close(qmh.cagr(1, 0.75, 2), 0.75 ** 0.5 - 1)


def test_volatility_drag_matches_simulation():
    r = 0.0004 + 0.02 * rng.standard_normal(400_000)
    geo = np.log1p(r).mean()
    assert abs(geo - qmh.volatility_drag(r.mean(), r.std())) < 2e-5


def test_annualize():
    assert close(qmh.annualize_vol(0.01, 252), 0.01 * math.sqrt(252))
    assert close(qmh.annualize_sharpe(0.1, 252), 0.1 * math.sqrt(252))


def test_leveraged_etf_decays_in_chop():
    r = [0.1, -1 / 11] * 20
    assert close(qmh.leveraged_etf_value(r, 1)[-1], 1.0, 1e-9)
    assert qmh.leveraged_etf_value(r, 3)[-1] < 0.5


# ------------------------------------------------------------------ 2 probability
def test_bayes():
    assert close(qmh.bayes(0.05, 0.9, 0.1), 0.045 / 0.14)


def test_expected_value():
    assert close(qmh.expected_value([3, -1], [0.4, 0.6]), 0.6)
    with pytest.raises(ValueError):
        qmh.expected_value([1, 2], [0.5, 0.6])


def test_variance_of_sum():
    assert close(qmh.portfolio_variance_two(0.5, 0.2, 0.5, 0.2, -1.0), 0.0)
    assert close(qmh.portfolio_variance_two(1, 0.2, 0, 0.1, 0.3), 0.04)


def test_binomial():
    tail = sum(qmh.binomial_prob(k, 10, 0.5) for k in range(7, 11))
    assert close(tail, 176 / 1024)
    assert close(sum(qmh.binomial_prob(k, 20, 0.3) for k in range(21)), 1.0)


def test_gamblers_ruin():
    assert close(qmh.gamblers_ruin(30, 100, 0.5), 0.7)
    assert qmh.gamblers_ruin(50, 100, 0.55) < qmh.gamblers_ruin(50, 100, 0.5) < qmh.gamblers_ruin(50, 100, 0.45)
    with pytest.raises(ValueError):
        qmh.gamblers_ruin(0, 10, 0.5)


# ------------------------------------------------------------------ 3 distributions
def test_normal_prob_and_quantile():
    assert close(qmh.normal_prob_below(0), 0.5)
    assert close(qmh.normal_prob_below(-0.03, 0, 0.01), 0.0013499, 1e-4)
    assert close(qmh.z_for_confidence(0.95), 1.644854, 1e-5)


def test_skew_and_kurtosis():
    x = rng.standard_normal(200_000)
    assert abs(qmh.skewness(x)) < 0.02 and abs(qmh.excess_kurtosis(x)) < 0.05
    assert qmh.skewness(np.r_[np.full(99, 0.01), -0.5]) < -5
    assert qmh.excess_kurtosis(rng.standard_t(5, 200_000)) > 3


def test_jarque_bera():
    jb_n, p_n = qmh.jarque_bera(rng.standard_normal(5000))
    jb_t, p_t = qmh.jarque_bera(rng.standard_t(3, 5000))
    assert p_n > 0.01 and p_t < 1e-6 and jb_t > jb_n


def test_lognormal_quantile_median():
    assert close(qmh.lognormal_price_quantile(100, 0.08, 0.3, 1, 0.5), qmh.gbm_median_price(100, 0.08, 0.3, 1))


# ------------------------------------------------------------------ 4 statistics
def test_t_stat():
    r = np.array([0.01, 0.02, 0.03, 0.0, 0.04])
    assert close(qmh.t_stat_mean(r), r.mean() / (r.std(ddof=1) / math.sqrt(5)))


def test_sharpe_se_normal_case():
    assert close(qmh.sharpe_std_error(0.0, 101), 0.1)
    assert qmh.sharpe_std_error(0.2, 100, skew=-1, kurt=6) > qmh.sharpe_std_error(0.2, 100)


def test_multiple_testing():
    assert close(qmh.bonferroni_threshold(0.05, 20), 0.0025)
    assert list(qmh.holm_reject([0.01, 0.04, 0.03, 0.005])) == [True, False, False, True]


def test_deflated_sharpe_falls_with_trials():
    sr = 0.1
    a = qmh.deflated_sharpe(sr, 1000, 2, 0.002)
    b = qmh.deflated_sharpe(sr, 1000, 1000, 0.002)
    assert 0 <= b < a <= 1


def test_min_track_record():
    assert close(qmh.min_track_record(0.5), 1 + 1.125 * (1.644854 / 0.5) ** 2, 1e-4)
    assert qmh.min_track_record(0.1, 0.2) == math.inf


# ------------------------------------------------------------------ 5 regression
def test_ols_alpha_beta_recovers_truth():
    m = 0.01 * rng.standard_normal(20000)
    a = 0.001 + 1.5 * m + 0.001 * rng.standard_normal(20000)
    alpha, beta = qmh.ols_alpha_beta(a, m)
    assert abs(beta - 1.5) < 0.01 and abs(alpha - 0.001) < 1e-4


def test_r_squared():
    y = np.arange(10.0)
    assert close(qmh.r_squared(y, y), 1.0) and close(qmh.r_squared(y, np.full(10, y.mean())), 0.0)


def test_capm_and_ir():
    assert close(qmh.capm_expected_return(0.04, 1.2, 0.09), 0.10)
    b = 0.01 * rng.standard_normal(5000)
    assert qmh.information_ratio(b, b) == 0.0
    assert qmh.information_ratio(b + 0.001 + 0.001 * rng.standard_normal(5000), b) > 5


def test_factor_exposures():
    F = rng.standard_normal((5000, 3))
    y = 0.2 + F @ np.array([1.0, -0.5, 0.25]) + 0.01 * rng.standard_normal(5000)
    assert np.allclose(qmh.factor_exposures(y, F), [0.2, 1.0, -0.5, 0.25], atol=0.01)


# ------------------------------------------------------------------ 6 portfolio
S2 = np.array([[0.01, 0.0], [0.0, 0.04]])


def test_portfolio_vol():
    assert close(qmh.portfolio_vol([1, 0], S2), 0.1)
    assert close(qmh.portfolio_vol([0.5, 0.5], S2), math.sqrt(0.25 * 0.05))


def test_min_variance_weights():
    assert np.allclose(qmh.min_variance_weights(S2), [0.8, 0.2])


def test_tangency_weights():
    w = qmh.tangency_weights([0.05, 0.05], S2)
    assert np.allclose(w, [0.8, 0.2])  # equal returns -> same as min variance here


def test_risk_contributions_sum_to_vol():
    S = np.array([[0.04, 0.006], [0.006, 0.01]])
    w = np.array([0.6, 0.4])
    assert close(qmh.risk_contributions(w, S).sum(), qmh.portfolio_vol(w, S))


def test_pca_explained():
    m = rng.standard_normal((3000, 1))
    R = m + 0.1 * rng.standard_normal((3000, 8))
    assert qmh.pca_explained(R, 1) > 0.95 and close(qmh.pca_explained(R, 8), 1.0)


# ------------------------------------------------------------------ 7 time series
def _ar1(phi, n=20000, seed=1):
    g = np.random.default_rng(seed)
    x = np.zeros(n)
    for t in range(1, n):
        x[t] = phi * x[t - 1] + g.standard_normal()
    return x


def test_autocorrelation_and_half_life():
    x = _ar1(0.9)
    assert abs(qmh.autocorrelation(x, 1) - 0.9) < 0.02
    assert abs(qmh.ar1_half_life(x) - math.log(0.5) / math.log(0.9)) < 0.5
    assert qmh.ar1_half_life(1.01 ** np.arange(200.0)) == math.inf  # explosive series never reverts


def test_adf_separates_walk_from_reverting():
    walk = np.cumsum(np.random.default_rng(9).standard_normal(3000))
    assert qmh.adf_stat(_ar1(0.9, 3000)) < -2.86 < qmh.adf_stat(walk)


def test_variance_ratio_and_hurst_on_random_walk():
    p = 100 * np.exp(np.cumsum(0.01 * rng.standard_normal(20000)))
    assert abs(qmh.variance_ratio(p, 5) - 1) < 0.08
    assert abs(qmh.hurst_exponent(p) - 0.5) < 0.08


def test_variance_ratio_detects_mean_reversion():
    lp = 0.01 * _ar1(0.5, 20000)
    assert qmh.variance_ratio(np.exp(lp), 10) < 0.5


# ------------------------------------------------------------------ 8 volatility
def test_realized_and_ewma():
    r = 0.01 * rng.standard_normal(50000)
    assert abs(qmh.realized_vol(r) - 0.01 * math.sqrt(252)) < 0.002
    e = qmh.ewma_vol(np.r_[np.full(100, 0.005), np.full(30, 0.05)])
    assert e[-1] > 5 * e[99]


def test_garch():
    w, a, b = 2e-6, 0.08, 0.9
    vl = w / (1 - a - b)
    assert close(qmh.garch_long_run_vol(w, a, b), math.sqrt(vl))
    assert close(qmh.garch_forecast(w, a, b, 0.0002, 0.0, horizon=10_000), vl, 1e-6)
    assert qmh.garch_forecast(w, a, b, vl, 0.05) > vl
    with pytest.raises(ValueError):
        qmh.garch_long_run_vol(1e-6, 0.5, 0.5)


def test_parkinson_matches_true_vol():
    g = np.random.default_rng(3)
    n, steps, sig = 3000, 390, 0.2
    lp = np.cumsum(sig / math.sqrt(252 * steps) * g.standard_normal((n, steps)), axis=1)
    h, l = np.exp(lp.max(axis=1)), np.exp(lp.min(axis=1))
    assert abs(qmh.parkinson_vol(h, l) - sig) < 0.02


# ------------------------------------------------------------------ 9 stochastic
def test_gbm_mean_median_ito():
    assert close(qmh.gbm_expected_price(100, 0.1, 2), 100 * math.exp(0.2))
    assert qmh.gbm_median_price(100, 0.1, 0.5, 10) < 100 < qmh.gbm_expected_price(100, 0.1, 10)
    assert close(qmh.ito_log_drift(0.08, 0.2), 0.06)


def test_barrier_probability_vs_simulation():
    g = np.random.default_rng(5)
    n, steps, sig, mu, t = 20000, 500, 0.3, 0.05, 1.0
    dt = t / steps
    lp = np.cumsum((mu - 0.5 * sig**2) * dt + sig * math.sqrt(dt) * g.standard_normal((n, steps)), axis=1)
    sim = (lp.max(axis=1) >= math.log(1.2)).mean()
    assert abs(qmh.barrier_hit_prob(100, 120, mu, sig, t) - sim) < 0.03
    assert qmh.barrier_hit_prob(100, 90, mu, sig, t) == 1.0


def test_monte_carlo_matches_black_scholes():
    price, se = qmh.monte_carlo_call(100, 100, 0.05, 0.2, 1, n_paths=400_000)
    assert abs(price - qmh.black_scholes(100, 100, 0.05, 0.2, 1)) < 4 * se


# ------------------------------------------------------------------ 10 derivatives
def test_black_scholes_known_value():
    assert close(qmh.black_scholes(100, 100, 0.05, 0.2, 1, "call"), 10.450584, 1e-6)
    assert close(qmh.black_scholes(100, 100, 0.05, 0.2, 1, "put"), 5.573526, 1e-6)
    with pytest.raises(ValueError):
        qmh.black_scholes(100, 100, 0.05, 0.2, 1, "straddle")


def test_put_call_parity_holds():
    c = qmh.black_scholes(110, 100, 0.03, 0.25, 0.5, "call", q=0.01)
    p = qmh.black_scholes(110, 100, 0.03, 0.25, 0.5, "put", q=0.01)
    assert close(qmh.put_call_parity_put(c, 110, 100, 0.03, 0.5, q=0.01), p)


@pytest.mark.parametrize("kind", ["call", "put"])
def test_greeks_match_finite_differences(kind):
    s, k, r, v, t, h = 100, 95, 0.03, 0.25, 0.75, 1e-4
    g = qmh.greeks(s, k, r, v, t, kind)
    bs = lambda **kw: qmh.black_scholes(kw.get("s", s), k, kw.get("r", r), kw.get("v", v), kw.get("t", t), kind)
    assert close(g["delta"], (bs(s=s + h) - bs(s=s - h)) / (2 * h), 1e-5)
    assert close(g["gamma"], (bs(s=s + 0.01) - 2 * bs() + bs(s=s - 0.01)) / 0.0001, 1e-3)
    assert close(g["vega"], (bs(v=v + h) - bs(v=v - h)) / (2 * h), 1e-4)
    assert close(g["theta"], -(bs(t=t + h) - bs(t=t - h)) / (2 * h), 1e-4)
    assert close(g["rho"], (bs(r=r + h) - bs(r=r - h)) / (2 * h), 1e-4)


@pytest.mark.parametrize("sig", [0.05, 0.2, 0.6, 1.5])
def test_implied_vol_roundtrip(sig):
    for kind in ("call", "put"):
        p = qmh.black_scholes(100, 110, 0.02, sig, 0.5, kind)
        assert close(qmh.implied_vol(p, 100, 110, 0.02, 0.5, kind), sig, 1e-6)


def test_forward_price():
    assert close(qmh.forward_price(100, 0.05, 1, 0.02), 100 * math.exp(0.03))


# ------------------------------------------------------------------ 11 risk
def test_var_and_es_normal():
    assert close(qmh.var_parametric(1_000_000, 0, 0.01, 0.99), 23263.48, 1e-5)
    r = 0.01 * rng.standard_normal(400_000)
    assert abs(qmh.var_historical(r, 0.99) - 0.023263) < 5e-4
    assert abs(qmh.cvar_historical(r, 0.99) - qmh.cvar_parametric(1, 0.01, 0.99)) < 5e-4
    assert qmh.cvar_parametric(1, 0.01, 0.99) > qmh.var_parametric(1, 0, 0.01, 0.99)


def test_max_drawdown():
    assert close(qmh.max_drawdown([100, 120, 90, 130, 104]), -0.25)
    assert qmh.max_drawdown([1, 2, 3]) == 0.0


def test_kelly():
    assert close(qmh.kelly_binary(0.6, 1, 1), 0.2)
    assert qmh.kelly_binary(0.4, 1, 1) < 0
    assert close(qmh.kelly_continuous(0.1, 0.2), 2.5)


def test_kelly_maximises_growth():
    p, b = 0.6, 1.0
    growth = lambda f: p * math.log(1 + f * b) + (1 - p) * math.log(1 - f)
    fs = np.linspace(0.01, 0.6, 600)
    assert abs(fs[np.argmax([growth(f) for f in fs])] - qmh.kelly_binary(p, b)) < 0.002


# ------------------------------------------------------------------ 12 execution
def test_vwap_twap():
    assert close(qmh.vwap([100, 101, 102], [1000, 3000, 1000]), 101.0)
    assert np.allclose(qmh.twap_schedule(1000, 4), 250)


def test_sqrt_impact_scaling():
    a = qmh.sqrt_impact(10_000, 1_000_000, 0.02)
    b = qmh.sqrt_impact(40_000, 1_000_000, 0.02)
    assert close(b / a, 2.0)


def test_almgren_chriss():
    flat = qmh.almgren_chriss_schedule(1000, 5, 0.0)
    front = qmh.almgren_chriss_schedule(1000, 5, 1.0)
    assert np.allclose(flat, 200) and close(front.sum(), 1000) and np.all(np.diff(front) < 0)


def test_roll_spread_recovers_spread():
    g = np.random.default_rng(15)
    mid = 100 + np.cumsum(0.005 * g.standard_normal(50000))
    trades = mid + 0.05 * g.choice([-1, 1], 50000)
    assert abs(qmh.roll_spread(trades) - 0.10) < 0.01
    assert qmh.roll_spread(np.arange(100.0) ** 1.5) == 0.0


def test_every_function_is_exported():
    assert len(qmh.FUNCTIONS) == 66 and all(callable(f) for f in qmh.FUNCTIONS)
