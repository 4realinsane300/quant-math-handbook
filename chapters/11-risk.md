# Chapter 11 · Risk & position sizing

> How much can you lose, and how much should you bet?

11.1 [Value at Risk](#111-value-at-risk)  
11.2 [Expected shortfall (CVaR)](#112-expected-shortfall-cvar)  
11.3 [Maximum drawdown](#113-maximum-drawdown)  
11.4 [Kelly criterion (binary bet)](#114-kelly-criterion-binary-bet)  
11.5 [Kelly criterion (continuous)](#115-kelly-criterion-continuous)

---

## 11.1 Value at Risk

$$
\text{VaR}_c = V\left(z_c\,\sigma\sqrt h - \mu h\right)
$$

**In plain English.** The loss you exceed only (1 - c) of the time. Parametric VaR assumes normality; historical VaR uses past returns as they were.

**Worked example.**

```python
import qmh
print(qmh.var_parametric(1_000_000, 0, 0.01, 0.99))   # 1M, 1% daily vol
import numpy as np
rng = np.random.default_rng(13)
print(qmh.var_historical(0.01 * rng.standard_t(3, 2500), 0.99, 1_000_000))
```

```text
23263.5
45792.5
```

**Where it's used.** Daily risk limits for any playbook book → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> What does VaR fail to tell you?</summary>

How bad losses are once you are beyond it. Two portfolios with the same 99% VaR can have very different average losses in the worst 1% of days.

</details>

Function: `qmh.var_parametric`, `qmh.var_historical`

---

## 11.2 Expected shortfall (CVaR)

$$
\text{ES}_c = \mathbb{E}[L \mid L > \text{VaR}_c], \qquad \text{ES}^{\mathcal N}_c = V\sigma\frac{\varphi(z_c)}{1 - c}
$$

**In plain English.** The average loss on the bad days beyond VaR. It sees the tail that VaR ignores, which is why regulators moved to it.

**Worked example.**

```python
import qmh
print(qmh.cvar_parametric(1_000_000, 0.01, 0.99))
import numpy as np
rng = np.random.default_rng(14)
print(qmh.cvar_historical(0.01 * rng.standard_t(3, 2500), 0.99, 1_000_000))
```

```text
26652.1
67582.2
```

**Where it's used.** Sizing short-vol (24) and carry (23) for their tails → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Why is expected shortfall 'coherent' while VaR is not?</summary>

ES is subadditive: the ES of a combined portfolio is never above the sum of the parts. VaR can violate this, penalising diversification.

</details>

Function: `qmh.cvar_historical`, `qmh.cvar_parametric`

---

## 11.3 Maximum drawdown

$$
\text{MDD} = \min_t\left(\frac{V_t}{\max_{s \le t} V_s} - 1\right)
$$

**In plain English.** The worst peak-to-trough fall. The number that decides whether investors (and you) stick with a strategy.

**Worked example.**

```python
import qmh
print(qmh.max_drawdown([100, 120, 90, 130, 104]))
```

```text
-0.25
```

**Where it's used.** Reported for every playbook strategy → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> After a 50% drawdown, what return do you need to get back to the peak?</summary>

+100%. A loss of x needs a gain of x / (1 - x) to recover.

</details>

Function: `qmh.max_drawdown`

---

## 11.4 Kelly criterion (binary bet)

$$
f^* = \frac{p}{\ell} - \frac{1 - p}{b}
$$

**In plain English.** The fraction of capital to bet that maximises long-run growth, for a bet that wins b or loses l per unit staked.

**Worked example.**

```python
import qmh
print(qmh.kelly_binary(p_win=0.55, win=1, loss=1))   # 55% coin at even money
```

```text
0.1
```

**Where it's used.** Fractional Kelly sizing (29) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> 60% win probability at even odds. Full Kelly fraction? Why do most traders use half?</summary>

f* = 0.6 - 0.4 = 20%. Half Kelly keeps about 75% of the growth with half the volatility, and protects against an overestimated edge.

</details>

Function: `qmh.kelly_binary`

---

## 11.5 Kelly criterion (continuous)

$$
f^* = \frac{\mu - r_f}{\sigma^2}
$$

**In plain English.** The growth-optimal leverage for a strategy with excess return mu and volatility sigma. Usually far higher than anyone should actually use.

**Worked example.**

```python
import qmh
print(qmh.kelly_continuous(0.08, 0.16, 0.02))
```

```text
2.34375
```

**Where it's used.** Fractional Kelly sizing (29) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> At full Kelly leverage, what is the growth rate of the strategy?</summary>

g = rf + (mu - rf)^2 / (2 sigma^2) = rf + SR^2 / 2. Beyond 2x Kelly, expected growth turns negative.

</details>

Function: `qmh.kelly_continuous`

---

[← Derivatives](10-derivatives.md) · [Execution & microstructure →](12-execution.md)
