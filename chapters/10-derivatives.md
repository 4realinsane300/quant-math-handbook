# Chapter 10 · Derivatives

> Price, hedge and reverse-engineer options.

10.1 [Black-Scholes](#101-black-scholes)  
10.2 [Put-call parity](#102-put-call-parity)  
10.3 [The Greeks](#103-the-greeks)  
10.4 [Implied volatility](#104-implied-volatility)  
10.5 [Forward price (cost of carry)](#105-forward-price-cost-of-carry)

---

## 10.1 Black-Scholes

$$
C = S N(d_1) - K e^{-rT} N(d_2), \quad d_{1,2} = \frac{\ln(S/K) + (r \pm \sigma^2/2)T}{\sigma\sqrt T}
$$

**In plain English.** The price of a European option if the stock follows GBM and you can hedge continuously. N(d2) is the risk-neutral chance of finishing in the money.

**Worked example.**

```python
import qmh
print(qmh.black_scholes(100, 100, 0.05, 0.2, 1, 'call'), qmh.black_scholes(100, 100, 0.05, 0.2, 1, 'put'))
```

```text
10.4506 5.57353
```

**Where it's used.** The pricing engine behind the vol surface in our videos → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Approximate value of an at-the-money call with r = 0?</summary>

About 0.4 * S * sigma * sqrt(T). With S = 100, sigma = 20%, T = 1, that is about 8.0 (exact BS: 7.97).

</details>

Function: `qmh.black_scholes`

---

## 10.2 Put-call parity

$$
C - P = S e^{-qT} - K e^{-rT}
$$

**In plain English.** A call minus a put with the same strike is a forward. This holds without any model; if it breaks, there is an arbitrage.

**Worked example.**

```python
import qmh
c = qmh.black_scholes(100, 100, 0.05, 0.2, 1, 'call')
print(qmh.put_call_parity_put(c, 100, 100, 0.05, 1))
```

```text
5.57353
```

**Where it's used.** Sanity check for any options data feed → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> S = 100, K = 100, r = 0, T = 1. A call trades at 10, the put at 8. What do you do?</summary>

Parity says C - P = 0 here, but it is 2. Sell the call, buy the put, buy the stock: lock in 2 risk-free.

</details>

Function: `qmh.put_call_parity_put`

---

## 10.3 The Greeks

$$
\Delta = N(d_1), \quad \Gamma = \frac{N'(d_1)}{S\sigma\sqrt T}, \quad \mathcal{V} = S N'(d_1)\sqrt T
$$

**In plain English.** Sensitivities of an option price: delta to the stock, gamma to delta itself, vega to volatility, theta to time passing.

**Worked example.**

```python
import qmh
g = qmh.greeks(100, 100, 0.05, 0.2, 1, 'call')
print({k: round(v, 4) for k, v in g.items()})
```

```text
{'delta': 0.6368, 'gamma': 0.0188, 'vega': 37.524, 'theta': -6.414, 'rho': 53.2325}
```

**Where it's used.** Hedging the short-vol trades in risk premia (24, 25) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Long gamma and short theta: explain the trade-off in one sentence.</summary>

A long option position profits from large moves (gamma) and pays for that every day through time decay (theta); you win if realised vol beats implied.

</details>

Function: `qmh.greeks`

---

## 10.4 Implied volatility

$$
\text{find } \sigma: \; BS(\sigma) = C_{\text{market}}, \qquad \sigma_{n+1} = \sigma_n - \frac{BS(\sigma_n) - C}{\mathcal{V}(\sigma_n)}
$$

**In plain English.** The volatility that makes Black-Scholes match the market price. It is how options are actually quoted.

**Worked example.**

```python
import qmh
print(qmh.implied_vol(12.0, 100, 100, 0.05, 1, 'call'))
```

```text
0.241117
```

**Where it's used.** The 'implied' side of the variance risk premium (24) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Why do out-of-the-money puts on stock indices usually have higher implied vol than calls (skew)?</summary>

Crash risk: investors pay up for downside protection and markets fall faster than they rise, so low strikes carry a premium.

</details>

Function: `qmh.implied_vol`

---

## 10.5 Forward price (cost of carry)

$$
F = S\,e^{(r - y)T}
$$

**In plain English.** The fair price today for delivery later: spot plus the financing cost, minus whatever holding the asset pays you (dividends, coupons, convenience).

**Worked example.**

```python
import qmh
print(qmh.forward_price(100, 0.05, 1, carry_yield=0.02))
```

```text
103.045
```

**Where it's used.** Carry (23) and term structure (25) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> A futures trades well above S e^{rT} with no dividends. Arbitrage?</summary>

Cash-and-carry: borrow at r, buy spot, sell the futures, deliver at expiry. Profit = F - S e^{rT}, ignoring costs.

</details>

Function: `qmh.forward_price`

---

[← Stochastic calculus](09-stochastic.md) · [Risk & position sizing →](11-risk.md)
