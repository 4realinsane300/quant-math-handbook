"""A two-minute tour: one formula from every chapter.

    python examples/tour.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import math  # noqa: E402
import qmh  # noqa: E402

print("1  +50% then -50% compounds to", f"{qmh.cagr(1, 1.5 * 0.5, 2):.1%} a year")
print("2  a passing backtest is real with probability", f"{qmh.bayes(0.05, 0.9, 0.1):.0%}")
print("3  95% / 99% z-scores:", round(qmh.z_for_confidence(0.95), 3), round(qmh.z_for_confidence(0.99), 3))
print("4  years to prove an annual Sharpe of 1:", round(qmh.min_track_record(1 / 252 ** 0.5) / 252, 1))
print("5  CAPM return for beta 1.2:", f"{qmh.capm_expected_return(0.04, 1.2, 0.09):.1%}")
print("6  min-variance mix of a 10% and a 20% vol asset:", qmh.min_variance_weights([[0.01, 0], [0, 0.04]]).round(2))
print("7  half-life when phi = 0.98:", round(math.log(0.5) / math.log(0.98), 1), "days")
print("8  GARCH long-run vol:", f"{qmh.garch_long_run_vol(2e-6, 0.08, 0.90) * 252 ** 0.5:.1%}")
print("9  median of a 60%-vol asset after 5y (mean +8%/y):", round(qmh.gbm_median_price(100, 0.08, 0.6, 5), 1))
print("10 ATM call, S=K=100, 20% vol, 1y, r=5%:", round(qmh.black_scholes(100, 100, 0.05, 0.2, 1), 2))
print("11 full Kelly leverage for 8% excess return at 16% vol:", round(qmh.kelly_continuous(0.08, 0.16), 2))
print("12 impact of trading 5% of daily volume at 2% daily vol:", f"{qmh.sqrt_impact(5, 100, 0.02):.2%}")
