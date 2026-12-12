# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Market-data tools (yfinance): the rate + index backdrop for equity research."""

from financeharness.tools.data.market import indices, rates

MARKET_DATA_SPECS = [rates.SPEC, indices.SPEC]

__all__ = ["MARKET_DATA_SPECS", "indices", "rates"]
