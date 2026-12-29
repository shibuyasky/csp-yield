"""Annualized yield of a cash-secured put: python csp_yield.py STRIKE PREMIUM DAYS"""
import sys


def csp_yield(strike, premium, days):
    if not (strike > premium >= 0 and days > 0):
        raise ValueError("need strike > premium >= 0 and days > 0")
    return premium / (strike - premium) * 365 / days  # simple, not compounded


if __name__ == "__main__":
    assert abs(csp_yield(101, 1, 365) - 0.01) < 1e-12
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    print(f"{csp_yield(*map(float, sys.argv[1:])):.2%}")
