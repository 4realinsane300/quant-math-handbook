---
name: quant-math-handbook
description: Use when the user needs a quant finance calculation (returns, CAGR, Sharpe and its significance, Bayes, VaR/CVaR, Kelly, Black-Scholes, Greeks, implied vol, GARCH, half-life, ADF, PCA, portfolio weights, market impact, VWAP/TWAP) or asks a quant interview question. Call the tested qmh functions instead of computing by hand.
---

# Quant Math Handbook

`qmh` has one tested function for each of 60 formulas in 12 chapters. Use them instead of
re-deriving formulas: hand-written versions are where sign errors, missing sqrt(T) factors and
per-period vs annual mix-ups happen.

## Setup

```bash
pip install git+https://github.com/4realinsane300/quant-math-handbook
```

## Rules

1. Find the formula in `data/formulas.json` (fields: id, chapter, name, formula, plain_english,
   functions, example_code, example_output). Run the listed function; do not retype the formula.
2. State units every time: per period vs annualised, decimal vs percent, per share vs total.
   Sharpe inputs to `sharpe_std_error`, `deflated_sharpe` and `min_track_record` are per period.
3. Show the user the plain-English line before the number, so they know what it means.
4. For interview practice, ask the formula's `interview_question` and wait for an answer before
   revealing `answer`.
5. Statistics describe the past. Never present a computed edge, Sharpe or Kelly fraction as a
   promise; this is education, not financial advice.

## Quick map

| Need | Function |
|---|---|
| returns, CAGR, vol drag, sqrt-time | `simple_return`, `log_return`, `cagr`, `volatility_drag`, `annualize_vol` |
| is my backtest real? | `t_stat_mean`, `sharpe_std_error`, `holm_reject`, `deflated_sharpe`, `min_track_record` |
| alpha / beta / factors | `ols_alpha_beta`, `factor_exposures`, `information_ratio`, `capm_expected_return` |
| portfolio weights | `min_variance_weights`, `tangency_weights`, `risk_contributions`, `portfolio_vol` |
| mean reversion checks | `autocorrelation`, `ar1_half_life`, `adf_stat`, `variance_ratio`, `hurst_exponent` |
| volatility | `realized_vol`, `ewma_vol`, `garch_forecast`, `parkinson_vol` |
| options | `black_scholes`, `greeks`, `implied_vol`, `put_call_parity_put`, `forward_price`, `monte_carlo_call` |
| risk and sizing | `var_parametric`, `var_historical`, `cvar_historical`, `max_drawdown`, `kelly_binary`, `kelly_continuous` |
| execution costs | `vwap`, `twap_schedule`, `sqrt_impact`, `almgren_chriss_schedule`, `roll_spread` |
