# Chapter 9 · Stochastic calculus

> The random-walk math under every option model.

9.1 [GBM expected price](#91-gbm-expected-price)  
9.2 [GBM median price](#92-gbm-median-price)  
9.3 [Ito's lemma (log price)](#93-itos-lemma-log-price)  
9.4 [Barrier hitting probability](#94-barrier-hitting-probability)  
9.5 [Monte Carlo pricing](#95-monte-carlo-pricing)

---

## 9.1 GBM expected price

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t \;\Rightarrow\; \mathbb{E}[S_t] = S_0 e^{\mu t}
$$

**In plain English.** Geometric Brownian motion is the default price model. Its average path grows at the drift mu.

**Worked example.**

```python
import qmh
print(qmh.gbm_expected_price(100, 0.08, 1))
```

```text
108.329
```

**Where it's used.** The model behind the synthetic markets in qsp.data → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Under GBM, does the expected price depend on volatility?</summary>

No, E[S_t] = S0 e^{mu t} regardless of sigma. Volatility changes the median and the spread, not the mean.

</details>

Function: `qmh.gbm_expected_price`

---

## 9.2 GBM median price

$$
\operatorname{median}(S_t) = S_0 e^{(\mu - \sigma^2/2)t}
$$

**In plain English.** The typical path ends below the average path. The mean is pulled up by a few huge winners.

**Worked example.**

```python
import qmh
print(qmh.gbm_median_price(100, 0.08, 0.6, 5))   # high vol, 5 years
```

```text
60.6531
```

**Where it's used.** Why most leveraged and high-vol bets end below expectations → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> mu = 10%, sigma = 50%. Over 10 years does the typical path grow?</summary>

Median growth rate = 0.10 - 0.125 = -2.5% a year, so the median path shrinks, while the mean grows at 10%.

</details>

Function: `qmh.gbm_median_price`

---

## 9.3 Ito's lemma (log price)

$$
d\ln S_t = \left(\mu - \tfrac{\sigma^2}{2}\right)dt + \sigma\,dW_t
$$

**In plain English.** Calculus for random processes has an extra term. Taking logs of a GBM subtracts half the variance from the drift: the same volatility drag as chapter 1.

**Worked example.**

```python
import qmh
print(qmh.ito_log_drift(0.08, 0.2))
```

```text
0.06
```

**Where it's used.** Connects volatility drag, Kelly and Black-Scholes → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> Where does the -sigma^2/2 term in Ito's lemma come from?</summary>

From the second-order Taylor term: (dW)^2 behaves like dt, so 1/2 * f''(S) * sigma^2 S^2 dt survives, and for f = ln S that is -sigma^2/2 dt.

</details>

Function: `qmh.ito_log_drift`

---

## 9.4 Barrier hitting probability

$$
P(\max_{s \le t} S_s \ge B) = \Phi\!\left(\tfrac{-b + \nu t}{\sigma\sqrt t}\right) + e^{2\nu b/\sigma^2}\Phi\!\left(\tfrac{-b - \nu t}{\sigma\sqrt t}\right)
$$

**In plain English.** The chance price touches a level at any time before t, not just ends above it. About twice the chance of ending above it, by the reflection principle.

**Worked example.**

```python
import qmh
import math
touch = qmh.barrier_hit_prob(100, 120, 0.0, 0.3, 1)          # touch 120 within a year
end_above = 1 - qmh.normal_prob_below(math.log(1.2), -0.045, 0.3)   # finish above 120
print(touch, end_above)
```

```text
0.493946 0.224304
```

**Where it's used.** Stop-loss and take-profit odds for any playbook trade → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> With zero drift, why is P(touching B) about twice P(ending above B)?</summary>

Reflection principle: every path that touches B and ends below has a mirror path that ends above B, so touching paths split roughly half and half.

</details>

Function: `qmh.barrier_hit_prob`

---

## 9.5 Monte Carlo pricing

$$
C \approx e^{-rT}\frac{1}{M}\sum_{j=1}^{M}\max\!\left(S_T^{(j)} - K, 0\right)
$$

**In plain English.** Simulate many price paths, compute the payoff on each, average and discount. Works for any payoff, at the cost of noise that shrinks with sqrt(paths).

**Worked example.**

```python
import qmh
print(qmh.monte_carlo_call(100, 100, 0.05, 0.2, 1))   # vs Black-Scholes 10.45
```

```text
(10.4512, 0.0232907)
```

**Where it's used.** Pricing anything without a closed form → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> To halve the Monte Carlo error, how many more paths do you need?</summary>

Four times as many, since the standard error falls with 1 / sqrt(M). Variance reduction (antithetic variates, control variates) is cheaper.

</details>

Function: `qmh.monte_carlo_call`

---

[← Volatility models](08-volatility.md) · [Derivatives →](10-derivatives.md)
