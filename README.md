<p align="center"><img src="assets/banner.png" alt="Quant Math Handbook" width="100%"></p>

<p align="center">
<a href="https://github.com/4realinsane300/quant-math-handbook/actions/workflows/tests.yml"><img src="https://github.com/4realinsane300/quant-math-handbook/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
<img src="https://img.shields.io/badge/chapters-12-7c5cff" alt="12 chapters">
<img src="https://img.shields.io/badge/formulas-60-3b7be8" alt="60 formulas">
<img src="https://img.shields.io/badge/tests-123%20passing-2e9b57" alt="123 tests">
<img src="https://img.shields.io/badge/python-3.10%2B-0f9fb0" alt="Python 3.10+">
<img src="https://img.shields.io/badge/dependencies-numpy%20only-d99a0c" alt="numpy only">
<img src="https://img.shields.io/badge/license-MIT-d8453b" alt="MIT">
<a href="https://x.com/ludoonchart"><img src="https://img.shields.io/badge/follow-%40ludoonchart-000000?logo=x" alt="Follow on X"></a>
</p>

<h3 align="center">The math quant firms hire for, from compounding to Black-Scholes to market impact.<br>Every formula: plain English, a worked example with real output, where traders use it, an interview question and a tested Python function.</h3>

---

## 🧠 What is this?

Quant finance looks like a wall of Greek letters. Underneath it is about 60 ideas that keep coming back: on trading desks, in research and in every quant interview. This handbook covers them in 12 chapters, and for every single formula you get:

- **The formula**, rendered properly.
- **Plain English**: what it means, in two sentences, without jargon.
- **A worked example** with code and its **real output** (CI re-runs every example and fails if the printed number changes).
- **Where it's used**: a link to the trading strategy in [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook) that depends on it.
- **An interview question** with the answer hidden until you click.
- **A Python function** in the `qmh` package, with tests (known values, finite-difference checks, simulations).

Only dependency: `numpy`. No scipy needed, normal quantiles are implemented and tested to 1e-8.

<p align="center"><img src="assets/one-sheet.png" alt="All 60 formulas on one sheet" width="100%"></p>

## ⚡ Install

```bash
pip install git+https://github.com/4realinsane300/quant-math-handbook
```

or clone it and run the tests:

```bash
git clone https://github.com/4realinsane300/quant-math-handbook
cd quant-math-handbook
pip install -e ".[test]"
pytest -q
```

## 🚀 Quick start

```python
import qmh

qmh.black_scholes(100, 100, 0.05, 0.2, 1)           # 10.4506
qmh.implied_vol(12.0, 100, 100, 0.05, 1)            # 0.2411
qmh.kelly_continuous(0.08, 0.16, rf=0.02)           # 2.34x leverage (use half)
qmh.bayes(prior=0.05, true_positive_rate=0.9, false_positive_rate=0.1)   # 0.32
qmh.min_track_record(1 / 252 ** 0.5) / 252          # 2.7 years to prove a Sharpe of 1
```

A tour of one formula per chapter:

```bash
python examples/tour.py
```

## 📚 The 12 chapters

| # | Chapter | Formulas |
|---:|---|---|
| **01** | [Returns & compounding](chapters/01-returns.md) | [Simple vs log returns](chapters/01-returns.md#11-simple-vs-log-returns) · [CAGR](chapters/01-returns.md#12-cagr) · [Volatility drag](chapters/01-returns.md#13-volatility-drag) · [Square-root-of-time scaling](chapters/01-returns.md#14-square-root-of-time-scaling) · [Leveraged ETF decay](chapters/01-returns.md#15-leveraged-etf-decay) |
| **02** | [Probability](chapters/02-probability.md) | [Bayes' rule](chapters/02-probability.md#21-bayes-rule) · [Expected value](chapters/02-probability.md#22-expected-value) · [Variance of a sum](chapters/02-probability.md#23-variance-of-a-sum) · [Binomial distribution](chapters/02-probability.md#24-binomial-distribution) · [Gambler's ruin](chapters/02-probability.md#25-gamblers-ruin) |
| **03** | [Distributions & fat tails](chapters/03-distributions.md) | [Normal CDF and quantiles](chapters/03-distributions.md#31-normal-cdf-and-quantiles) · [Skewness](chapters/03-distributions.md#32-skewness) · [Excess kurtosis](chapters/03-distributions.md#33-excess-kurtosis) · [Jarque-Bera test](chapters/03-distributions.md#34-jarque-bera-test) · [Lognormal prices](chapters/03-distributions.md#35-lognormal-prices) |
| **04** | [Statistics & testing](chapters/04-statistics.md) | [t-statistic of a mean return](chapters/04-statistics.md#41-t-statistic-of-a-mean-return) · [Standard error of the Sharpe ratio](chapters/04-statistics.md#42-standard-error-of-the-sharpe-ratio) · [Multiple testing (Bonferroni & Holm)](chapters/04-statistics.md#43-multiple-testing-bonferroni--holm) · [Deflated Sharpe ratio](chapters/04-statistics.md#44-deflated-sharpe-ratio) · [Minimum track record length](chapters/04-statistics.md#45-minimum-track-record-length) |
| **05** | [Regression & factors](chapters/05-regression.md) | [OLS alpha and beta](chapters/05-regression.md#51-ols-alpha-and-beta) · [R-squared](chapters/05-regression.md#52-r-squared) · [CAPM](chapters/05-regression.md#53-capm) · [Information ratio](chapters/05-regression.md#54-information-ratio) · [Multi-factor exposures](chapters/05-regression.md#55-multi-factor-exposures) |
| **06** | [Portfolios & linear algebra](chapters/06-portfolio.md) | [Portfolio volatility](chapters/06-portfolio.md#61-portfolio-volatility) · [Minimum-variance portfolio](chapters/06-portfolio.md#62-minimum-variance-portfolio) · [Tangency (max-Sharpe) portfolio](chapters/06-portfolio.md#63-tangency-max-sharpe-portfolio) · [Risk contributions](chapters/06-portfolio.md#64-risk-contributions) · [PCA explained variance](chapters/06-portfolio.md#65-pca-explained-variance) |
| **07** | [Time series](chapters/07-time-series.md) | [Autocorrelation](chapters/07-time-series.md#71-autocorrelation) · [AR(1) half-life](chapters/07-time-series.md#72-ar1-half-life) · [Augmented Dickey-Fuller statistic](chapters/07-time-series.md#73-augmented-dickey-fuller-statistic) · [Variance ratio](chapters/07-time-series.md#74-variance-ratio) · [Hurst exponent](chapters/07-time-series.md#75-hurst-exponent) |
| **08** | [Volatility models](chapters/08-volatility.md) | [Realised volatility](chapters/08-volatility.md#81-realised-volatility) · [EWMA volatility](chapters/08-volatility.md#82-ewma-volatility) · [GARCH(1,1) forecast](chapters/08-volatility.md#83-garch11-forecast) · [GARCH long-run volatility](chapters/08-volatility.md#84-garch-long-run-volatility) · [Parkinson range volatility](chapters/08-volatility.md#85-parkinson-range-volatility) |
| **09** | [Stochastic calculus](chapters/09-stochastic.md) | [GBM expected price](chapters/09-stochastic.md#91-gbm-expected-price) · [GBM median price](chapters/09-stochastic.md#92-gbm-median-price) · [Ito's lemma (log price)](chapters/09-stochastic.md#93-itos-lemma-log-price) · [Barrier hitting probability](chapters/09-stochastic.md#94-barrier-hitting-probability) · [Monte Carlo pricing](chapters/09-stochastic.md#95-monte-carlo-pricing) |
| **10** | [Derivatives](chapters/10-derivatives.md) | [Black-Scholes](chapters/10-derivatives.md#101-black-scholes) · [Put-call parity](chapters/10-derivatives.md#102-put-call-parity) · [The Greeks](chapters/10-derivatives.md#103-the-greeks) · [Implied volatility](chapters/10-derivatives.md#104-implied-volatility) · [Forward price (cost of carry)](chapters/10-derivatives.md#105-forward-price-cost-of-carry) |
| **11** | [Risk & position sizing](chapters/11-risk.md) | [Value at Risk](chapters/11-risk.md#111-value-at-risk) · [Expected shortfall (CVaR)](chapters/11-risk.md#112-expected-shortfall-cvar) · [Maximum drawdown](chapters/11-risk.md#113-maximum-drawdown) · [Kelly criterion (binary bet)](chapters/11-risk.md#114-kelly-criterion-binary-bet) · [Kelly criterion (continuous)](chapters/11-risk.md#115-kelly-criterion-continuous) |
| **12** | [Execution & microstructure](chapters/12-execution.md) | [VWAP](chapters/12-execution.md#121-vwap) · [TWAP](chapters/12-execution.md#122-twap) · [Square-root market impact](chapters/12-execution.md#123-square-root-market-impact) · [Almgren-Chriss optimal execution](chapters/12-execution.md#124-almgren-chriss-optimal-execution) · [Roll spread estimator](chapters/12-execution.md#125-roll-spread-estimator) |

## 🧭 Your path

| You are | Read first | Then |
|---|---|---|
| **New to trading math** | 1 Returns, 2 Probability | 11 Risk & sizing |
| **Trader who wants an edge you can trust** | 4 Statistics & testing | 7 Time series, 12 Execution |
| **Options trader** | 10 Derivatives | 8 Volatility, 9 Stochastic calculus |
| **Portfolio / factor investor** | 5 Regression, 6 Portfolios | 11 Risk & sizing |
| **Preparing for a quant interview** | Every <details> question, chapters 2, 4, 9, 10 | Ask the [tutor prompt](data/tutor_prompt.txt) to quiz you |
| **Building an AI trading agent** | [`SKILL.md`](skills/quant-math-handbook/SKILL.md) | [`data/formulas.json`](data/formulas.json) |

## 🛡️ Why you can trust the numbers

1. **Known values.** Black-Scholes is checked against the textbook 10.4506 / 5.5735, normal quantiles to 1e-5, Kelly against a brute-force growth maximisation.
2. **Finite differences.** Every Greek is compared with a numerical derivative of the price.
3. **Simulations.** Barrier probabilities, Parkinson volatility, Monte Carlo pricing and volatility drag are checked against simulated markets.
4. **Round trips.** Implied vol recovers the input volatility from 5% to 150%, for calls and puts.
5. **Docs that cannot drift.** [`tests/test_docs.py`](tests/test_docs.py) runs all 60 worked examples and compares the output with what the chapter shows.

## 🤖 Use it with any AI

- **Coding agents (Claude Code, Codex, Cursor, Grok Bot...)**: add [`skills/quant-math-handbook/SKILL.md`](skills/quant-math-handbook/SKILL.md). The agent calls tested `qmh` functions instead of retyping formulas and always states per-period vs annual units.
- **Chat (ChatGPT, Claude, Gemini, Grok)**: paste [`data/tutor_prompt.txt`](data/tutor_prompt.txt) for a personal course with quizzes.
- **Data**: all 60 formulas in [`data/formulas.json`](data/formulas.json) and [`data/formulas.csv`](data/formulas.csv), including example code, real output and interview Q&A.

## 🔗 Companion repo

The math tells you *why*. **[quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook)** shows *how*: 30 strategies (momentum, pairs, stat arb, carry, risk parity...) built on these formulas, with backtests and tests.

## 🗂️ Repo layout

```
qmh/          the package, one module per chapter (ch01_returns.py ... ch12_execution.py)
chapters/     12 chapters: formula, plain English, worked example + output, usage, interview Q&A
tests/        123 tests: known values, finite differences, simulations, docs examples
data/         formulas.json, formulas.csv, tutor_prompt.txt
skills/       SKILL.md for coding agents
examples/     tour.py
scripts/      catalog.py (single source of truth), build_docs.py
```

## ⭐ Support

If this saved you a semester of textbooks, star the repo and follow [@ludoonchart](https://x.com/ludoonchart) on X.

## ⚖️ License & disclaimer

MIT. Education only, **not financial advice**. Formulas describe models, and models are wrong in exactly the moments that matter most: fat tails, regime changes and liquidity crunches. Not affiliated with any firm mentioned.
