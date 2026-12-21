"""Example module: replace with real project logic."""

import pandas as pd


def simple_returns(prices: pd.Series) -> pd.Series:
    """Compute simple (arithmetic) returns from a price series.

    r_t = P_t / P_{t-1} - 1

    Args:
        prices: Price series ordered from oldest to newest. Must be strictly positive.

    Returns:
        Series of the same length and index as ``prices``. The first value is NaN
        because there is no previous price.

    Raises:
        ValueError: If any price is zero, negative or missing.
    """
    if prices.isna().any():
        raise ValueError("prices contain missing values")
    if (prices <= 0).any():
        raise ValueError("prices must be strictly positive")
    return prices / prices.shift(1) - 1
