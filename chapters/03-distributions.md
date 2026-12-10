# Chapter 3 · Distributions & fat tails

> Markets are not normal. Here is how to measure how not normal.

3.1 [Normal CDF and quantiles](#31-normal-cdf-and-quantiles)  
3.2 [Skewness](#32-skewness)  
3.3 [Excess kurtosis](#33-excess-kurtosis)  
3.4 [Jarque-Bera test](#34-jarque-bera-test)  
3.5 [Lognormal prices](#35-lognormal-prices)

---

## 3.1 Normal CDF and quantiles

$$
P(X < x) = \Phi\!\left(\frac{x-\mu}{\sigma}\right), \qquad z_c = \Phi^{-1}(c)
$$

**In plain English.** Under a normal model, how likely is a move below some level, and how many standard deviations correspond to a given confidence.

**Worked example.**

```python
import qmh
print(qmh.normal_prob_below(-0.03, 0, 0.01))   # -3% day with 1% daily vol
print(qmh.z_for_confidence(0.95), qmh.z_for_confidence(0.99))
```

```text
0.0013499
1.64485 2.32635
```

**Where it's used.** Thresholds in z-score reversion (06) and VaR → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/02-mean-reversion.md)

<details>
<summary><b>Interview question:</b> Under normality, how often should a 5-sigma daily drop happen? What does that tell you about markets?</summary>

About once every 14,000 years of trading days (p ~ 2.9e-7). Such moves happen every few years, so real returns have far fatter tails than normal.

</details>

Function: `qmh.normal_prob_below`, `qmh.z_for_confidence`

---

## 3.2 Skewness

$$
S = \frac{\mathbb{E}[(X-\mu)^3]}{\sigma^3}
$$

**In plain English.** Whether the big surprises are on the downside (negative) or the upside (positive). Short-volatility strategies have steady gains and negative skew.

**Worked example.**

```python
import qmh
import numpy as np
r = np.r_[np.full(99, 0.01), -0.5]   # 99 small wins, one crash
print(qmh.skewness(r))
```

```text
-9.84937
```

**Where it's used.** The hidden risk in the variance risk premium (24) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Two strategies have the same mean and volatility. One has skew -2, the other +2. Which one do you prefer and why?</summary>

The +2 one. Same average and spread, but its surprises are big gains rather than big losses, so the worst case is much milder.

</details>

Function: `qmh.skewness`

---

## 3.3 Excess kurtosis

$$
K = \frac{\mathbb{E}[(X-\mu)^4]}{\sigma^4} - 3
$$

**In plain English.** How fat the tails are. Zero for a normal distribution; daily stock returns are often 5 or more.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(0)
print(qmh.excess_kurtosis(rng.standard_normal(100_000)))
print(qmh.excess_kurtosis(rng.standard_t(4, 100_000)))
```

```text
0.0239512
15.2203
```

**Where it's used.** Why the playbook reports max drawdown, not just Sharpe → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Why does high kurtosis make a normal-based VaR dangerous?</summary>

Kurtosis means more mass in the extreme tails. A normal VaR puts too little probability there, so real losses beyond VaR are more frequent and larger.

</details>

Function: `qmh.excess_kurtosis`

---

## 3.4 Jarque-Bera test

$$
JB = \frac{n}{6}\left(S^2 + \frac{K^2}{4}\right) \sim \chi^2_2
$$

**In plain English.** A single number that tests whether returns could be normal, using skew and kurtosis together. A large JB means 'definitely not normal'.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(1)
print(qmh.jarque_bera(rng.standard_normal(2000)))
print(qmh.jarque_bera(rng.standard_t(3, 2000)))
```

```text
(0.682652, 0.710827)
(50269.2, 0.0)
```

**Where it's used.** A quick health check before trusting any normal-based model → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/02-mean-reversion.md)

<details>
<summary><b>Interview question:</b> Your 10 years of daily returns give JB = 4,500. What do you conclude?</summary>

The p-value is essentially zero: the returns are not normal. Any model assuming normality (parametric VaR, plain Sharpe) needs to be treated with caution.

</details>

Function: `qmh.jarque_bera`

---

## 3.5 Lognormal prices

$$
\ln S_T \sim \mathcal{N}\!\left(\ln S_0 + \left(\mu - \tfrac{\sigma^2}{2}\right)T,\ \sigma^2 T\right)
$$

**In plain English.** If log returns are normal, prices are lognormal: they can't go below zero and have a long right tail. Gives price ranges for any probability.

**Worked example.**

```python
import qmh
# 5% and 95% price range in 1 year for S0=100, mu=8%, vol=30%
print(qmh.lognormal_price_quantile(100, 0.08, 0.3, 1, 0.05), qmh.lognormal_price_quantile(100, 0.08, 0.3, 1, 0.95))
```

```text
63.2259 169.631
```

**Where it's used.** The price model behind Black-Scholes and Kronos-style fans → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Why is the 95% range of a lognormal price asymmetric around today's price?</summary>

Equal moves in log space are unequal in price space: +x in log is a bigger dollar gain than -x is a loss, so the upper bound is further away than the lower one.

</details>

Function: `qmh.lognormal_price_quantile`

---

[← Probability](02-probability.md) · [Statistics & testing →](04-statistics.md)
