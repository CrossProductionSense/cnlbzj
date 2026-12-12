# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Equity data tools (yfinance): reference, prices, fundamentals, ratios, comps, estimates."""

from financeharness.tools.data.equity import (
    comps,
    estimates,
    fundamentals,
    prices,
    ratios,
    reference,
)

EQUITY_DATA_SPECS = [
    reference.SPEC,
    prices.SPEC,
    fundamentals.SPEC,
    ratios.SPEC,
    comps.SPEC,
    estimates.SPEC,
]

__all__ = [
    "EQUITY_DATA_SPECS",
    "comps",
    "estimates",
    "fundamentals",
    "prices",
    "ratios",
    "reference",
]
