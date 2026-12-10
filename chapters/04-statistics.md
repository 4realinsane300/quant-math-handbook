# Chapter 4 · Statistics & testing

> Is the edge real, or did you just get lucky after 200 tries?

4.1 [t-statistic of a mean return](#41-t-statistic-of-a-mean-return)  
4.2 [Standard error of the Sharpe ratio](#42-standard-error-of-the-sharpe-ratio)  
4.3 [Multiple testing (Bonferroni & Holm)](#43-multiple-testing-bonferroni--holm)  
4.4 [Deflated Sharpe ratio](#44-deflated-sharpe-ratio)  
4.5 [Minimum track record length](#45-minimum-track-record-length)

---

## 4.1 t-statistic of a mean return

$$
t = \frac{\bar r}{s / \sqrt{n}}
$$

**In plain English.** How many standard errors the average return is away from zero. Rule of thumb: above 2 is interesting, above 3 if you tested many ideas.

**Worked example.**

```python
import qmh
import numpy as np
rng = np.random.default_rng(2)
r = 0.0005 + 0.01 * rng.standard_normal(1000)
print(qmh.t_stat_mean(r))
```

```text
0.861021
```

**Where it's used.** Checking every playbook backtest before trusting it → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> An annual Sharpe ratio of 1 measured over 4 years. What is the approximate t-stat?</summary>

t is about SR * sqrt(years) = 1 * 2 = 2. Barely significant, and not at all after testing many ideas.

</details>

Function: `qmh.t_stat_mean`

---

## 4.2 Standard error of the Sharpe ratio

$$
SE(\widehat{SR}) = \sqrt{\frac{1 - \gamma_3 SR + \frac{\gamma_4 - 1}{4} SR^2}{n - 1}}
$$

**In plain English.** How uncertain a measured Sharpe ratio is. Negative skew and fat tails make it more uncertain than the textbook formula suggests.

**Worked example.**

```python
import qmh
sr_d = 1.0 / 252 ** 0.5   # annual Sharpe 1, daily
se = qmh.sharpe_std_error(sr_d, n=252 * 3)
print(se * 252 ** 0.5)   # annualised SE over 3 years
```

```text
0.578305
```

**Where it's used.** Why short samples in the playbook sanity table mean little → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> A strategy shows annual Sharpe 1.5 over 2 years. Roughly what is the 95% confidence interval?</summary>

SE is about sqrt((1 + 0.5*SR^2)/years), around 0.9, so the interval is roughly 1.5 +/- 1.8: anywhere from negative to over 3.

</details>

Function: `qmh.sharpe_std_error`

---

## 4.3 Multiple testing (Bonferroni & Holm)

$$
\alpha_{\text{each}} = \frac{\alpha}{m}, \qquad \text{Holm: } p_{(k)} \le \frac{\alpha}{m - k + 1}
$$

**In plain English.** Test 100 ideas at 5% and about 5 will 'work' by pure luck. Tighten the bar by the number of tests you ran.

**Worked example.**

```python
import qmh
print(qmh.bonferroni_threshold(0.05, 100))
print(qmh.holm_reject([0.0001, 0.004, 0.03, 0.2], alpha=0.05))
```

```text
0.0005
[ True True False False]
```

**Where it's used.** Calendar effects like turn-of-the-month (28) live or die here → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> You tried 20 indicator settings and the best has p = 0.01. Significant at 5% after Bonferroni?</summary>

The threshold is 0.05 / 20 = 0.0025. 0.01 is above it, so no.

</details>

Function: `qmh.bonferroni_threshold`, `qmh.holm_reject`

---

## 4.4 Deflated Sharpe ratio

$$
DSR = \Phi\!\left(\frac{(\widehat{SR} - SR_0)\sqrt{n-1}}{\sqrt{1 - \gamma_3\widehat{SR} + \frac{\gamma_4-1}{4}\widehat{SR}^2}}\right)
$$

**In plain English.** The probability your best backtest is real after accounting for how many versions you tried. SR0 is the Sharpe you would expect from the luckiest of N worthless strategies.

**Worked example.**

```python
import qmh
sr_d = 2.0 / 252 ** 0.5   # best of 100 tries: annual Sharpe 2
print(qmh.deflated_sharpe(sr_d, n=252 * 2, n_trials=100, var_trials=(0.5 / 252 ** 0.5) ** 2))
```

```text
0.849407
```

**Where it's used.** The right way to read any 'best setting' in a parameter sweep → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/06-regime.md)

<details>
<summary><b>Interview question:</b> Why does the bar SR0 rise with the number of trials?</summary>

The maximum of N noisy Sharpe estimates grows with N (roughly like sqrt(2 ln N) standard deviations), so the best of many random strategies looks good by chance.

</details>

Function: `qmh.deflated_sharpe`

---

## 4.5 Minimum track record length

$$
\text{MinTRL} = 1 + \left(1 - \gamma_3 SR + \tfrac{\gamma_4 - 1}{4}SR^2\right)\left(\frac{z_c}{SR - SR^*}\right)^2
$$

**In plain English.** How long a track record must be before a given Sharpe is statistically convincing. Spoiler: much longer than most people think.

**Worked example.**

```python
import qmh
sr_d = 1.0 / 252 ** 0.5
print(qmh.min_track_record(sr_d) / 252, 'years for annual Sharpe 1')
```

```text
2.71488 years for annual Sharpe 1
```

**Where it's used.** How long to paper trade a playbook strategy before believing it → [quant-strategies-playbook](https://github.com/4realinsane300/quant-strategies-playbook/blob/main/docs/01-trend.md)

<details>
<summary><b>Interview question:</b> Roughly how many years do you need to be 95% sure an annual Sharpe of 0.5 is above zero?</summary>

About (1.645 / 0.5)^2, so roughly 11 years. Low-Sharpe strategies need very long histories.

</details>

Function: `qmh.min_track_record`

---

[← Distributions & fat tails](03-distributions.md) · [Regression & factors →](05-regression.md)
