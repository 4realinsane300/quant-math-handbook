# Chapter 12 · Execution & microstructure

> Where paper profits go to die: spreads, impact and timing.

12.1 [VWAP](#121-vwap)  
12.2 [TWAP](#122-twap)  
12.3 [Square-root market impact](#123-square-root-market-impact)  
12.4 [Almgren-Chriss optimal execution](#124-almgren-chriss-optimal-execution)  
12.5 [Roll spread estimator](#125-roll-spread-estimator)

---

## 12.1 VWAP

$$
\text{VWAP} = \frac{\sum_i p_i v_i}{\sum_i v_i}
$$

**In plain English.** The volume-weighted average price over a period. The benchmark most execution desks are judged against.

**Worked example.**

```python
import qmh
print(qmh.vwap([100, 101, 102], [1000, 3000, 1000]))
```

```text
101.0
```

**Where it's used.** The fill benchmark for any live playbook strategy → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Why can an execution algo 'beat VWAP' and still cost the fund money?</summary>

If the order itself pushed the price, VWAP moved with it. Beating a benchmark you influenced says little about the true cost versus the arrival price.

</details>

Function: `qmh.vwap`

---

## 12.2 TWAP

$$
q_i = \frac{Q}{n}
$$

**In plain English.** Split a big order into equal slices over time. Simple and predictable, which also makes it easy for others to detect.

**Worked example.**

```python
import qmh
print(qmh.twap_schedule(10_000, 8))
```

```text
[1250. 1250. 1250. 1250. 1250. 1250. 1250. 1250.]
```

**Where it's used.** The baseline schedule in Almgren-Chriss → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> When is TWAP better than VWAP execution?</summary>

When the intraday volume profile is unknown or unreliable (illiquid assets, crypto at odd hours), or when you want to minimise signalling around predictable volume spikes.

</details>

Function: `qmh.twap_schedule`

---

## 12.3 Square-root market impact

$$
\frac{\Delta P}{P} \approx Y\,\sigma_{\text{day}}\sqrt{\frac{Q}{\text{ADV}}}
$$

**In plain English.** The price moves against you roughly with the square root of your size relative to daily volume. It is the main cost that limits how much money a strategy can run.

**Worked example.**

```python
import qmh
print(qmh.sqrt_impact(qty=50_000, adv=1_000_000, daily_vol=0.02))   # 5% of ADV
```

```text
0.00447214
```

**Where it's used.** Why short-term reversal (09) can't scale → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/02-mean-reversion.md)

<details>
<summary><b>Interview question:</b> Trading 4x more shares: how much more total impact cost?</summary>

Cost per share rises by sqrt(4) = 2x, and you trade 4x the shares, so total cost is about 8x.

</details>

Function: `qmh.sqrt_impact`

---

## 12.4 Almgren-Chriss optimal execution

$$
x_j = X\,\frac{\sinh\left(\kappa(T - t_j)\right)}{\sinh(\kappa T)}
$$

**In plain English.** Balances impact (trade slowly) against price risk (trade fast). Higher risk aversion or volatility front-loads the order; kappa = 0 is TWAP.

**Worked example.**

```python
import qmh
print(qmh.almgren_chriss_schedule(10_000, 5, kappa=0.0).round(0))
print(qmh.almgren_chriss_schedule(10_000, 5, kappa=0.8).round(0))
```

```text
[2000. 2000. 2000. 2000. 2000.]
[5513. 2484. 1133. 545. 325.]
```

**Where it's used.** Executing any playbook rebalance at size → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Volatility doubles. How should the optimal schedule change?</summary>

Kappa rises with sqrt(risk aversion * sigma^2 / impact), so trading moves earlier: more of the order is done in the first slices to cut exposure to price swings.

</details>

Function: `qmh.almgren_chriss_schedule`

---

## 12.5 Roll spread estimator

$$
s = 2\sqrt{-\operatorname{Cov}(\Delta P_t, \Delta P_{t-1})}
$$

**In plain English.** Estimates the effective bid-ask spread from trade prices alone: bouncing between bid and ask creates negative autocorrelation in price changes.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(15)
mid = 100 + np.cumsum(0.01 * rng.standard_normal(5000))
trades = mid + 0.05 * rng.choice([-1, 1], 5000)   # spread = 0.10
print(qmh.roll_spread(trades))
```

```text
0.100954
```

**Where it's used.** Estimating costs for the backtest cost_bps setting → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/02-mean-reversion.md)

<details>
<summary><b>Interview question:</b> Why does the Roll estimator sometimes return nothing (positive covariance)?</summary>

Momentum or information-driven trading adds positive autocorrelation that swamps the bid-ask bounce, so the model's assumption fails on that sample.

</details>

Function: `qmh.roll_spread`

---

[← Risk & position sizing](11-risk.md) · [README →](../README.md)
