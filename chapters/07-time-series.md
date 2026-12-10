# Chapter 7 · Time series

> Does today tell you anything about tomorrow?

7.1 [Autocorrelation](#71-autocorrelation)  
7.2 [AR(1) half-life](#72-ar1-half-life)  
7.3 [Augmented Dickey-Fuller statistic](#73-augmented-dickey-fuller-statistic)  
7.4 [Variance ratio](#74-variance-ratio)  
7.5 [Hurst exponent](#75-hurst-exponent)

---

## 7.1 Autocorrelation

$$
\rho_k = \frac{\operatorname{Cov}(x_t, x_{t-k})}{\operatorname{Var}(x_t)}
$$

**In plain English.** How much a series is correlated with its own past. Positive in returns means momentum, negative means reversal.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(7)
e = rng.standard_normal(5000)
x = e.copy()
for t in range(1, 5000):
    x[t] = 0.3 * x[t - 1] + e[t]
print(qmh.autocorrelation(x, 1), qmh.autocorrelation(e, 1))
```

```text
0.31163 0.0103085
```

**Where it's used.** The statistical root of momentum (01) vs reversal (09) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Daily returns have lag-1 autocorrelation of -0.05 in a liquid stock. Tradeable?</summary>

It suggests mild reversal, but the expected gain per trade is tiny compared with the spread and impact. Statistically real is not the same as profitable after costs.

</details>

Function: `qmh.autocorrelation`

---

## 7.2 AR(1) half-life

$$
x_t = c + \phi x_{t-1} + \varepsilon_t, \qquad t_{1/2} = \frac{\ln 0.5}{\ln \phi}
$$

**In plain English.** How long a deviation takes to shrink by half. The natural holding period of a mean-reversion trade.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(8)
x = np.zeros(5000)
for t in range(1, 5000):
    x[t] = 0.9 * x[t - 1] + rng.standard_normal()
print(qmh.ar1_half_life(x))   # theory: ln 0.5 / ln 0.9 = 6.6
```

```text
6.3698
```

**Where it's used.** OU reversion (10) and pairs trading (11) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/02-mean-reversion.md)

<details>
<summary><b>Interview question:</b> phi = 0.98 on daily data. Half-life, and what does it imply for a trade?</summary>

ln 0.5 / ln 0.98, about 34 days. Expect to hold for weeks and to need capital patient enough for that.

</details>

Function: `qmh.ar1_half_life`

---

## 7.3 Augmented Dickey-Fuller statistic

$$
\Delta x_t = a + \gamma x_{t-1} + \varepsilon_t, \qquad t_\gamma = \frac{\hat\gamma}{SE(\hat\gamma)}
$$

**In plain English.** Tests whether a series wanders forever (unit root) or gets pulled back to a mean. Very negative = mean reverting.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(9)
walk = np.cumsum(rng.standard_normal(2000))
ar = np.zeros(2000)
for t in range(1, 2000):
    ar[t] = 0.9 * ar[t - 1] + rng.standard_normal()
print(qmh.adf_stat(walk), qmh.adf_stat(ar))
```

```text
-1.60543 -9.40465
```

**Where it's used.** The cointegration check behind pairs trading (11) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/03-stat-arb.md)

<details>
<summary><b>Interview question:</b> Why can't you use the normal t-table for the Dickey-Fuller statistic?</summary>

Under the null of a unit root the statistic does not follow a t distribution; its critical values are more negative (about -2.86 at 5% with a constant, vs -1.65).

</details>

Function: `qmh.adf_stat`

---

## 7.4 Variance ratio

$$
VR(q) = \frac{\operatorname{Var}(r_t^{(q)})}{q\,\operatorname{Var}(r_t)}
$$

**In plain English.** Compare the variance of q-day returns with q times the 1-day variance. Above 1 the series trends, below 1 it mean reverts, 1 is a random walk.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(10)
rw = 100 * np.exp(np.cumsum(0.01 * rng.standard_normal(5000)))
print(qmh.variance_ratio(rw, 5))
```

```text
0.985862
```

**Where it's used.** Choosing between the trend and reversion families → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> VR(10) = 1.4 on an asset. Which playbook family fits better?</summary>

Trend following: 10-day moves are more variable than independent daily moves would imply, so moves tend to continue.

</details>

Function: `qmh.variance_ratio`

---

## 7.5 Hurst exponent

$$
\operatorname{std}(x_{t+\ell} - x_t) \propto \ell^{H}
$$

**In plain English.** How fast price ranges grow with the horizon. H = 0.5 random walk, above 0.5 trending, below 0.5 mean reverting.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(11)
rw = 100 * np.exp(np.cumsum(0.01 * rng.standard_normal(5000)))
print(qmh.hurst_exponent(rw))
```

```text
0.47661
```

**Where it's used.** Regime detection, like the efficiency-ratio switch (26) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> Why is the Hurst exponent unreliable on short samples?</summary>

It is estimated from a regression on few lags with heavily overlapping data, so the estimate is noisy and biased; random walks often show H far from 0.5 on short windows.

</details>

Function: `qmh.hurst_exponent`

---

[← Portfolios & linear algebra](06-portfolio.md) · [Volatility models →](08-volatility.md)
