"""quant-math-handbook: the math behind quant trading, one tested function per formula.

    import qmh
    qmh.black_scholes(100, 100, 0.04, 0.2, 1.0)
    qmh.kelly_continuous(0.10, 0.20)
"""
from ._util import norm_cdf, norm_pdf, norm_ppf
from .ch01_returns import *  # noqa: F401,F403
from .ch02_probability import *  # noqa: F401,F403
from .ch03_distributions import *  # noqa: F401,F403
from .ch04_statistics import *  # noqa: F401,F403
from .ch05_regression import *  # noqa: F401,F403
from .ch06_portfolio import *  # noqa: F401,F403
from .ch07_time_series import *  # noqa: F401,F403
from .ch08_volatility import *  # noqa: F401,F403
from .ch09_stochastic import *  # noqa: F401,F403
from .ch10_derivatives import *  # noqa: F401,F403
from .ch11_risk import *  # noqa: F401,F403
from .ch12_execution import *  # noqa: F401,F403
from . import (ch01_returns, ch02_probability, ch03_distributions, ch04_statistics, ch05_regression, ch06_portfolio,  # noqa: E402
               ch07_time_series, ch08_volatility, ch09_stochastic, ch10_derivatives, ch11_risk, ch12_execution)

__version__ = "1.0.0"
CHAPTERS = [ch01_returns, ch02_probability, ch03_distributions, ch04_statistics, ch05_regression, ch06_portfolio,
            ch07_time_series, ch08_volatility, ch09_stochastic, ch10_derivatives, ch11_risk, ch12_execution]
FUNCTIONS = [getattr(m, n) for m in CHAPTERS for n in m.__all__]
