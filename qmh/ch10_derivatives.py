"""Chapter 10 - Derivatives."""
from __future__ import annotations

import math

from ._util import norm_cdf, norm_pdf

__all__ = ["black_scholes", "put_call_parity_put", "greeks", "implied_vol", "forward_price"]


def _d1d2(s, k, r, sigma, t, q=0.0):
    d1 = (math.log(s / k) + (r - q + 0.5 * sigma * sigma) * t) / (sigma * math.sqrt(t))
    return d1, d1 - sigma * math.sqrt(t)


def black_scholes(s: float, k: float, r: float, sigma: float, t: float, kind: str = "call", q: float = 0.0) -> float:
    """Black-Scholes price: C = S e^{-qT} N(d1) - K e^{-rT} N(d2),  P = K e^{-rT} N(-d2) - S e^{-qT} N(-d1)."""
    d1, d2 = _d1d2(s, k, r, sigma, t, q)
    if kind == "call":
        return float(s * math.exp(-q * t) * norm_cdf(d1) - k * math.exp(-r * t) * norm_cdf(d2))
    if kind == "put":
        return float(k * math.exp(-r * t) * norm_cdf(-d2) - s * math.exp(-q * t) * norm_cdf(-d1))
    raise ValueError("kind must be 'call' or 'put'")


def put_call_parity_put(call: float, s: float, k: float, r: float, t: float, q: float = 0.0) -> float:
    """Put-call parity: C - P = S e^{-qT} - K e^{-rT}. Returns the put price implied by a call."""
    return call - s * math.exp(-q * t) + k * math.exp(-r * t)


def greeks(s: float, k: float, r: float, sigma: float, t: float, kind: str = "call", q: float = 0.0) -> dict:
    """Black-Scholes Greeks: delta, gamma, vega (per 1.00 of vol), theta (per year) and rho."""
    d1, d2 = _d1d2(s, k, r, sigma, t, q)
    pdf = float(norm_pdf(d1))
    gamma = math.exp(-q * t) * pdf / (s * sigma * math.sqrt(t))
    vega = s * math.exp(-q * t) * pdf * math.sqrt(t)
    if kind == "call":
        delta = math.exp(-q * t) * float(norm_cdf(d1))
        theta = -s * math.exp(-q * t) * pdf * sigma / (2 * math.sqrt(t)) - r * k * math.exp(-r * t) * float(norm_cdf(d2)) + q * s * math.exp(-q * t) * float(norm_cdf(d1))
        rho = k * t * math.exp(-r * t) * float(norm_cdf(d2))
    else:
        delta = -math.exp(-q * t) * float(norm_cdf(-d1))
        theta = -s * math.exp(-q * t) * pdf * sigma / (2 * math.sqrt(t)) + r * k * math.exp(-r * t) * float(norm_cdf(-d2)) - q * s * math.exp(-q * t) * float(norm_cdf(-d1))
        rho = -k * t * math.exp(-r * t) * float(norm_cdf(-d2))
    return {"delta": delta, "gamma": gamma, "vega": vega, "theta": theta, "rho": rho}


def implied_vol(price: float, s: float, k: float, r: float, t: float, kind: str = "call", q: float = 0.0,
                tol: float = 1e-10, max_iter: int = 100) -> float:
    """Implied volatility: solve BS(sigma) = price with Newton's method (vega as derivative), falling
    back to bisection if Newton leaves the bracket."""
    lo, hi, sig = 1e-6, 5.0, 0.3
    for _ in range(max_iter):
        diff = black_scholes(s, k, r, sig, t, kind, q) - price
        if abs(diff) < tol:
            return sig
        if diff > 0:
            hi = sig
        else:
            lo = sig
        v = greeks(s, k, r, sig, t, kind, q)["vega"]
        nxt = sig - diff / v if v > 1e-12 else 0.5 * (lo + hi)
        sig = nxt if lo < nxt < hi else 0.5 * (lo + hi)
    return sig


def forward_price(spot: float, r: float, t: float, carry_yield: float = 0.0) -> float:
    """Cost-of-carry forward: F = S e^{(r - y) T}, where y is a dividend, coupon or convenience yield."""
    return spot * math.exp((r - carry_yield) * t)
