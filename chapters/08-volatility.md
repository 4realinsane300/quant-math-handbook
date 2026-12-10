# Chapter 8 · Volatility models

> Forecast risk, the one thing in markets that is actually predictable.

8.1 [Realised volatility](#81-realised-volatility)  
8.2 [EWMA volatility](#82-ewma-volatility)  
8.3 [GARCH(1,1) forecast](#83-garch11-forecast)  
8.4 [GARCH long-run volatility](#84-garch-long-run-volatility)  
8.5 [Parkinson range volatility](#85-parkinson-range-volatility)

---

## 8.1 Realised volatility

$$
\sigma_{RV} = \sqrt{\frac{N}{n}\sum_{t=1}^{n} r_t^2}
$$

**In plain English.** What volatility actually was. Option traders compare it with implied volatility to decide whether options are cheap or rich.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(12)
print(qmh.realized_vol(0.0126 * rng.standard_normal(252)))   # ~20% annual
```

```text
0.188625
```

**Where it's used.** The 'realised' side of the variance risk premium (24) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Why do option traders often compute realised vol without subtracting the mean?</summary>

Over short windows the mean is tiny and noisy; dropping it reduces estimation error and matches how variance swaps are settled.

</details>

Function: `qmh.realized_vol`

---

## 8.2 EWMA volatility

$$
\sigma_t^2 = \lambda\,\sigma_{t-1}^2 + (1 - \lambda)\,r_{t-1}^2
$$

**In plain English.** A moving estimate that weights recent days more. RiskMetrics uses lambda = 0.94 for daily data.

**Worked example.**

```python
import qmh
import numpy as np
r = np.r_[np.full(50, 0.005), np.full(10, 0.04)]   # calm, then a storm
print(qmh.ewma_vol(r)[[49, 59]])
```

```text
[0.0049 0.0264]
```

**Where it's used.** A better vol estimate for volatility targeting (21) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> What is the effective memory (half-life) of an EWMA with lambda = 0.94?</summary>

ln 0.5 / ln 0.94, about 11 days.

</details>

Function: `qmh.ewma_vol`

---

## 8.3 GARCH(1,1) forecast

$$
\sigma_{t+1}^2 = \omega + \alpha r_t^2 + \beta\sigma_t^2, \qquad \sigma_{t+h}^2 = V_L + (\alpha+\beta)^{h-1}(\sigma_{t+1}^2 - V_L)
$$

**In plain English.** Volatility clusters and mean reverts. GARCH forecasts tomorrow's variance from today's shock and today's variance, then decays toward a long-run level.

**Worked example.**

```python
import qmh
w, a, b = 2e-6, 0.08, 0.90
print(qmh.garch_forecast(w, a, b, last_var=0.0002, last_ret=-0.04) ** 0.5)
print(qmh.garch_forecast(w, a, b, 0.0002, -0.04, horizon=60) ** 0.5)
```

```text
0.0176068
0.0127969
```

**Where it's used.** Forecasting the vol that sizes every playbook position → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> alpha + beta = 0.99. What does that say about volatility shocks?</summary>

They are very persistent: a shock's effect decays by only 1% a day, half-life about 69 days.

</details>

Function: `qmh.garch_forecast`

---

## 8.4 GARCH long-run volatility

$$
V_L = \frac{\omega}{1 - \alpha - \beta}
$$

**In plain English.** The level GARCH volatility is pulled back to. Requires alpha + beta below 1.

**Worked example.**

```python
import qmh
print(qmh.garch_long_run_vol(2e-6, 0.08, 0.90) * 252 ** 0.5)   # annualised
```

```text
0.158745
```

**Where it's used.** Anchor for vol targeting and VaR → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> omega = 1e-6, alpha = 0.1, beta = 0.85. Long-run daily vol?</summary>

V_L = 1e-6 / 0.05 = 2e-5, so daily vol = sqrt(2e-5), about 0.45%, or about 7.1% a year.

</details>

Function: `qmh.garch_long_run_vol`

---

## 8.5 Parkinson range volatility

$$
\sigma^2 = \frac{1}{4\ln 2}\,\mathbb{E}\!\left[\ln^2\frac{H}{L}\right]
$$

**In plain English.** Estimates volatility from daily highs and lows instead of closes. Uses more information, so it is much more precise for the same number of days.

**Worked example.**

```python
import qmh
import numpy as np
h, l = np.full(20, 101.0), np.full(20, 99.0)
print(qmh.parkinson_vol(h, l))
```

```text
0.190679
```

**Where it's used.** An alternative to ATR in the breakout strategy (27) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> Why does the Parkinson estimator underestimate volatility in markets with overnight gaps?</summary>

It only sees the intraday range; moves between yesterday's close and today's open never show up in the high-low.

</details>

Function: `qmh.parkinson_vol`

---

[← Time series](07-time-series.md) · [Stochastic calculus →](09-stochastic.md)
