# Chapter 1 · Returns & compounding

> How money actually grows, and why volatility quietly eats it.

1.1 [Simple vs log returns](#11-simple-vs-log-returns)  
1.2 [CAGR](#12-cagr)  
1.3 [Volatility drag](#13-volatility-drag)  
1.4 [Square-root-of-time scaling](#14-square-root-of-time-scaling)  
1.5 [Leveraged ETF decay](#15-leveraged-etf-decay)

---

## 1.1 Simple vs log returns

$$
R = \frac{P_1}{P_0} - 1, \qquad r = \ln\frac{P_1}{P_0}
$$

**In plain English.** Simple returns are what your account shows. Log returns add up across time, which makes multi-period math clean. For small moves they are almost equal.

**Worked example.**

```python
import qmh
print(qmh.simple_return(100, 110), qmh.log_return(100, 110))
print(qmh.simple_return(100, 50), qmh.log_return(100, 50))
```

```text
0.1 0.0953102
-0.5 -0.693147
```

**Where it's used.** Every backtest in the playbook works on returns → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> A stock goes from 100 to 50 and back to 100. What are the two simple returns and the two log returns?</summary>

Simple: -50% then +100%, which looks asymmetric. Log: -0.693 then +0.693, which sum to zero, exactly matching the round trip.

</details>

Function: `qmh.simple_return`, `qmh.log_return`

---

## 1.2 CAGR

$$
\text{CAGR} = \left(\frac{V_T}{V_0}\right)^{1/T} - 1
$$

**In plain English.** The constant yearly return that would turn the starting value into the ending value. The honest way to quote multi-year performance.

**Worked example.**

```python
import qmh
print(qmh.cagr(10_000, 25_000, 5))   # 10k -> 25k in 5 years
```

```text
0.201124
```

**Where it's used.** Reported by qsp.backtest for every strategy → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> A fund made +50% one year and -50% the next. Average return 0%. What is the CAGR?</summary>

Value goes 1 -> 1.5 -> 0.75, so CAGR = 0.75^(1/2) - 1, about -13.4% a year. Averages lie; compounding does not.

</details>

Function: `qmh.cagr`

---

## 1.3 Volatility drag

$$
g \approx \mu - \frac{\sigma^2}{2}
$$

**In plain English.** Your compound growth rate is the average return minus half the variance. Two strategies with the same average return grow at different speeds if one is more volatile.

**Worked example.**

```python
import qmh
print(qmh.volatility_drag(0.10, 0.20))   # 10% avg, 20% vol
print(qmh.volatility_drag(0.10, 0.50))   # same avg, 50% vol
```

```text
0.08
-0.025
```

**Where it's used.** Why the playbook sizes with volatility targeting (21) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Asset A: mean 8%, vol 10%. Asset B: mean 12%, vol 40%. Which compounds faster?</summary>

A: 0.08 - 0.005 = 7.5%. B: 0.12 - 0.08 = 4%. The higher average return compounds slower because of the drag.

</details>

Function: `qmh.volatility_drag`

---

## 1.4 Square-root-of-time scaling

$$
\sigma_{\text{year}} = \sigma_{\text{day}}\sqrt{252}, \qquad SR_{\text{year}} = SR_{\text{day}}\sqrt{252}
$$

**In plain English.** Volatility grows with the square root of time, not linearly, if returns are independent. The same rule annualises a Sharpe ratio.

**Worked example.**

```python
import qmh
print(qmh.annualize_vol(0.01))      # 1% daily vol
print(qmh.annualize_sharpe(0.1))     # 0.1 daily Sharpe
```

```text
0.158745
1.58745
```

**Where it's used.** qsp.sharpe annualises with sqrt(periods_per_year) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Why does sqrt-of-time understate risk for a trending asset?</summary>

It assumes independent returns. With positive autocorrelation, moves pile up in the same direction and multi-day variance grows faster than linearly in time.

</details>

Function: `qmh.annualize_vol`, `qmh.annualize_sharpe`

---

## 1.5 Leveraged ETF decay

$$
V_t = V_{t-1}(1 + L\,r_t) \;\Rightarrow\; g_L \approx L\mu - \frac{L^2\sigma^2}{2}
$$

**In plain English.** A daily-reset 2x or 3x fund multiplies the daily return, not the long-run return. In a choppy market it bleeds even if the index ends flat.

**Worked example.**

```python
import qmh
r = [0.10, -0.0909] * 10   # index: +10%, -9.09% repeated = back to start
print(qmh.leveraged_etf_value(r, 1)[-1], qmh.leveraged_etf_value(r, 3)[-1])
```

```text
1.0001 0.570912
```

**Where it's used.** The math behind volatility targeting and Kelly caps in the playbook → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> The index is flat after a month of big swings. Is a 3x daily ETF also flat?</summary>

No. Decay scales with L^2 sigma^2 / 2, so a 3x fund loses roughly 9 times the variance drag of the index and ends below where it started.

</details>

Function: `qmh.leveraged_etf_value`

---

[← README](../README.md) · [Probability →](02-probability.md)
