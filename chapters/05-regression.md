# Chapter 5 · Regression & factors

> Separate skill (alpha) from riding the market (beta).

5.1 [OLS alpha and beta](#51-ols-alpha-and-beta)  
5.2 [R-squared](#52-r-squared)  
5.3 [CAPM](#53-capm)  
5.4 [Information ratio](#54-information-ratio)  
5.5 [Multi-factor exposures](#55-multi-factor-exposures)

---

## 5.1 OLS alpha and beta

$$
\beta = \frac{\operatorname{Cov}(r_a, r_m)}{\operatorname{Var}(r_m)}, \qquad \alpha = \bar r_a - \beta \bar r_m
$$

**In plain English.** Beta is how much an asset moves with the market. Alpha is the return left over: the part you might credit to skill.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(3)
m = 0.01 * rng.standard_normal(1000)
a = 0.0002 + 1.3 * m + 0.005 * rng.standard_normal(1000)
print(qmh.ols_alpha_beta(a, m))
```

```text
(0.000279234, 1.31294)
```

**Where it's used.** Betting against beta (18) and residual momentum (20) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/04-cross-section.md)

<details>
<summary><b>Interview question:</b> A fund returned 20% when the market made 15%. Its beta is 1.5 and rf = 0. Alpha?</summary>

Expected from beta: 1.5 * 15% = 22.5%. Alpha = 20% - 22.5% = -2.5%. It underperformed for the risk it took.

</details>

Function: `qmh.ols_alpha_beta`

---

## 5.2 R-squared

$$
R^2 = 1 - \frac{\sum (y - \hat y)^2}{\sum (y - \bar y)^2}
$$

**In plain English.** The share of the variance a model explains. In return forecasting, an R-squared of 1% can already be a valuable signal.

**Worked example.**

```python
import qmh
import numpy as np
y = np.array([1.0, 2.0, 3.0, 4.0])
print(qmh.r_squared(y, [1.1, 1.9, 3.2, 3.8]))
```

```text
0.98
```

**Where it's used.** Judging any forecast that feeds a playbook filter → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/04-cross-section.md)

<details>
<summary><b>Interview question:</b> Why is a daily return forecast with R-squared 0.5% not useless?</summary>

Applied across thousands of trades and assets with low costs, a tiny correlation compounds into a meaningful Sharpe. Fundamental law: IR ~ IC * sqrt(breadth).

</details>

Function: `qmh.r_squared`

---

## 5.3 CAPM

$$
\mathbb{E}[r_i] = r_f + \beta_i\left(\mathbb{E}[r_m] - r_f\right)
$$

**In plain English.** Expected return should rise only with market risk (beta). Anything earned beyond that is alpha, or a risk factor CAPM misses.

**Worked example.**

```python
import qmh
print(qmh.capm_expected_return(rf=0.04, beta=1.2, market_return=0.09))
```

```text
0.1
```

**Where it's used.** The model that low-vol (17) and BAB (18) contradict → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/04-cross-section.md)

<details>
<summary><b>Interview question:</b> CAPM predicts a beta-0 stock earns the risk-free rate. What does the low-volatility anomaly find?</summary>

Low-beta stocks earn more than CAPM predicts and high-beta stocks less: the security market line is too flat.

</details>

Function: `qmh.capm_expected_return`

---

## 5.4 Information ratio

$$
IR = \frac{\overline{r_p - r_b}}{\sigma(r_p - r_b)}\sqrt{N}
$$

**In plain English.** Sharpe ratio for active management: excess return over a benchmark divided by how far you deviate from it (tracking error).

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(4)
b = 0.01 * rng.standard_normal(1000)
p = b + 0.0002 + 0.002 * rng.standard_normal(1000)
print(qmh.information_ratio(p, b))
```

```text
2.01179
```

**Where it's used.** Scoring factor portfolios (19) against an index → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/04-cross-section.md)

<details>
<summary><b>Interview question:</b> Fundamental law of active management: IC = 0.05 on 400 independent bets a year. Expected IR?</summary>

IR ~ IC * sqrt(breadth) = 0.05 * 20 = 1.0.

</details>

Function: `qmh.information_ratio`

---

## 5.5 Multi-factor exposures

$$
r_t = a + \sum_k b_k f_{k,t} + \varepsilon_t, \qquad \hat b = (X^\top X)^{-1}X^\top y
$$

**In plain English.** Regress returns on several factors (market, size, value, momentum) to see what a strategy is really exposed to.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(5)
F = 0.01 * rng.standard_normal((1000, 2))
y = 0.8 * F[:, 0] - 0.3 * F[:, 1] + 0.002 * rng.standard_normal(1000)
print(qmh.factor_exposures(y, F))
```

```text
[ 0. 0.7946 -0.2905]
```

**Where it's used.** Checking that a 'new' playbook signal isn't just momentum in disguise → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/04-cross-section.md)

<details>
<summary><b>Interview question:</b> Your stock picker's alpha disappears once you add a momentum factor. What happened?</summary>

The 'alpha' was momentum exposure. Factor regressions separate genuine skill from known, cheaply replicable factors.

</details>

Function: `qmh.factor_exposures`

---

[← Statistics & testing](04-statistics.md) · [Portfolios & linear algebra →](06-portfolio.md)
