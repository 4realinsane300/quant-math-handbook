# Chapter 6 · Portfolios & linear algebra

> Combine assets so the whole is safer than the parts.

6.1 [Portfolio volatility](#61-portfolio-volatility)  
6.2 [Minimum-variance portfolio](#62-minimum-variance-portfolio)  
6.3 [Tangency (max-Sharpe) portfolio](#63-tangency-max-sharpe-portfolio)  
6.4 [Risk contributions](#64-risk-contributions)  
6.5 [PCA explained variance](#65-pca-explained-variance)

---

## 6.1 Portfolio volatility

$$
\sigma_p = \sqrt{w^\top \Sigma\, w}
$$

**In plain English.** The general version of variance-of-a-sum for any number of assets, using the covariance matrix.

**Worked example.**

```python
import qmh
import numpy as np
S = np.array([[0.04, 0.006], [0.006, 0.01]])   # 20% and 10% vol, rho 0.3
print(qmh.portfolio_vol([0.6, 0.4], S))
```

```text
0.137405
```

**Where it's used.** Risk parity (22) and every multi-asset playbook strategy → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Why does a portfolio of N uncorrelated assets with equal weights and vol sigma have vol sigma / sqrt(N)?</summary>

w = 1/N, so variance = N * (1/N)^2 * sigma^2 = sigma^2 / N, and vol = sigma / sqrt(N).

</details>

Function: `qmh.portfolio_vol`

---

## 6.2 Minimum-variance portfolio

$$
w = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^\top\Sigma^{-1}\mathbf{1}}
$$

**In plain English.** The lowest-risk mix of assets. It needs no return forecasts, which is why it is robust in practice.

**Worked example.**

```python
import qmh
import numpy as np
S = np.array([[0.04, 0.006], [0.006, 0.01]])
print(qmh.min_variance_weights(S))
```

```text
[0.1053 0.8947]
```

**Where it's used.** Close cousin of low-volatility (17) and risk parity (22) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Two uncorrelated assets with vols 10% and 20%. Minimum-variance weights?</summary>

Weights are proportional to 1/sigma^2: 100 and 25, so 80% / 20%.

</details>

Function: `qmh.min_variance_weights`

---

## 6.3 Tangency (max-Sharpe) portfolio

$$
w \propto \Sigma^{-1}(\mu - r_f\mathbf{1})
$$

**In plain English.** The portfolio with the highest Sharpe ratio. Elegant, but extremely sensitive to the expected-return inputs, which are hard to estimate.

**Worked example.**

```python
import qmh
import numpy as np
S = np.array([[0.04, 0.006], [0.006, 0.01]])
print(qmh.tangency_weights([0.08, 0.04], S, rf=0.02))
```

```text
[0.5217 0.4783]
```

**Where it's used.** Why the playbook prefers simple risk-based weights → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Why do mean-variance optimisers often produce extreme, unstable weights?</summary>

They invert the covariance matrix and treat noisy return estimates as exact, so small input errors get amplified into large bets ('error maximisation').

</details>

Function: `qmh.tangency_weights`

---

## 6.4 Risk contributions

$$
RC_i = \frac{w_i (\Sigma w)_i}{\sigma_p}, \qquad \sum_i RC_i = \sigma_p
$$

**In plain English.** How much of the total risk each position is responsible for. A 60/40 portfolio gets about 90% of its risk from stocks.

**Worked example.**

```python
import qmh
import numpy as np
S = np.array([[0.16**2, 0], [0, 0.05**2]])   # stocks 16%, bonds 5%
rc = qmh.risk_contributions([0.6, 0.4], S)
print(rc / rc.sum())
```

```text
[0.9584 0.0416]
```

**Where it's used.** Risk parity (22) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Why does a position's risk contribution depend on the rest of the portfolio?</summary>

It includes its covariance with everything else (Sigma w). A volatile asset that hedges the rest can even have a negative contribution.

</details>

Function: `qmh.risk_contributions`

---

## 6.5 PCA explained variance

$$
\Sigma = V\Lambda V^\top, \qquad \text{share}_k = \frac{\sum_{j \le k}\lambda_j}{\sum_j \lambda_j}
$$

**In plain English.** Principal components find the few hidden drivers behind many assets. In stocks the first one is the market.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(6)
m = rng.standard_normal((500, 1))
R = m + 0.8 * rng.standard_normal((500, 10))
print(qmh.pca_explained(R, k=1))
```

```text
0.654897
```

**Where it's used.** PCA stat arb (14) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/03-stat-arb.md)

<details>
<summary><b>Interview question:</b> In a yield curve PCA, what do the first three components usually represent?</summary>

Level (all rates move together), slope (short vs long end) and curvature (the middle vs the wings). Together they explain over 95% of moves.

</details>

Function: `qmh.pca_explained`

---

[← Regression & factors](05-regression.md) · [Time series →](07-time-series.md)
