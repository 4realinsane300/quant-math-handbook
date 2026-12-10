# Chapter 2 · Probability

> Thinking in odds: the language every quant interview starts with.

2.1 [Bayes' rule](#21-bayes-rule)  
2.2 [Expected value](#22-expected-value)  
2.3 [Variance of a sum](#23-variance-of-a-sum)  
2.4 [Binomial distribution](#24-binomial-distribution)  
2.5 [Gambler's ruin](#25-gamblers-ruin)

---

## 2.1 Bayes' rule

$$
P(H \mid S) = \frac{P(S \mid H)\,P(H)}{P(S \mid H)P(H) + P(S \mid \neg H)P(\neg H)}
$$

**In plain English.** Update a belief with evidence. In research: given that a backtest passed, how likely is the strategy actually real?

**Worked example.**

```python
import qmh
# 10% of ideas are real, a real one passes 80% of the time, a fake one 20%
print(qmh.bayes(prior=0.10, true_positive_rate=0.8, false_positive_rate=0.2))
```

```text
0.307692
```

**Where it's used.** Why the playbook insists on held-out tests → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> Only 5% of strategy ideas have a real edge. Your test catches 90% of real ones and wrongly passes 10% of fake ones. A strategy passes. Probability it is real?</summary>

0.9*0.05 / (0.9*0.05 + 0.1*0.95) = 0.045 / 0.14, about 32%. Most passing strategies are still fake.

</details>

Function: `qmh.bayes`

---

## 2.2 Expected value

$$
\mathbb{E}[X] = \sum_i p_i\, x_i
$$

**In plain English.** The probability-weighted average outcome. A trade is worth taking only if its expected value after costs is positive.

**Worked example.**

```python
import qmh
# win 3 with 40%, lose 1 with 60%
print(qmh.expected_value([3, -1], [0.4, 0.6]))
```

```text
0.6
```

**Where it's used.** The edge every playbook strategy is trying to capture → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> You roll a die and get paid the face value, or you can roll again once and take the second roll. Strategy and expected value?</summary>

Second roll is worth 3.5, so keep 4, 5 or 6 and re-roll 1-3. EV = 0.5*5 + 0.5*3.5 = 4.25.

</details>

Function: `qmh.expected_value`

---

## 2.3 Variance of a sum

$$
\operatorname{Var}(w_1X + w_2Y) = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\rho\sigma_1\sigma_2
$$

**In plain English.** Risk of a combination depends on how the parts move together. Low correlation is what makes diversification work.

**Worked example.**

```python
import qmh
v = qmh.portfolio_variance_two(0.5, 0.2, 0.5, 0.2, rho=0.0)
print(v ** 0.5)   # two 20%-vol assets, uncorrelated
```

```text
0.141421
```

**Where it's used.** The core of risk parity (22) and ensembles (30) → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/05-risk-premia.md)

<details>
<summary><b>Interview question:</b> Two assets with equal vol and correlation -1. Which weights give zero risk?</summary>

50/50. The variance becomes 0.25 s^2 + 0.25 s^2 - 0.5 s^2 = 0: every move in one is offset by the other.

</details>

Function: `qmh.portfolio_variance_two`

---

## 2.4 Binomial distribution

$$
P(K = k) = \binom{n}{k} p^k (1-p)^{n-k}
$$

**In plain English.** The chance of exactly k successes in n independent tries. Useful to ask whether a hit rate is better than a coin flip.

**Worked example.**

```python
import qmh
# 60 winners out of 100 trades if the true hit rate is 50%
print(qmh.binomial_prob(60, 100, 0.5))
```

```text
0.0108439
```

**Where it's used.** Checking whether a strategy's hit rate beats chance → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/02-mean-reversion.md)

<details>
<summary><b>Interview question:</b> A trader wins 7 of 10 trades. If skill were zero (p = 0.5), what is the chance of 7 or more wins?</summary>

(C(10,7) + C(10,8) + C(10,9) + C(10,10)) / 1024 = 176/1024, about 17%. Not impressive at all.

</details>

Function: `qmh.binomial_prob`

---

## 2.5 Gambler's ruin

$$
P_{\text{ruin}} = \frac{(q/p)^i - (q/p)^N}{1 - (q/p)^N}
$$

**In plain English.** Even with a small edge, starting capital that is small compared to your bet size gives a real chance of going broke before you get rich.

**Worked example.**

```python
import qmh
print(qmh.gamblers_ruin(capital=10, target=100, p_win=0.51))
print(qmh.gamblers_ruin(capital=50, target=100, p_win=0.51))
```

```text
0.664136
0.119175
```

**Where it's used.** Why Kelly sizing (29) caps leverage → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> Fair coin, you have 30, you stop at 0 or 100. Probability of reaching 100?</summary>

With p = 0.5, P(win) = i / N = 30%. Ruin probability is 70%.

</details>

Function: `qmh.gamblers_ruin`

---

[← Returns & compounding](01-returns.md) · [Distributions & fat tails →](03-distributions.md)
