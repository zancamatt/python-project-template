import numpy as np
import pandas as pd
import pytest

from project_name.example import simple_returns


def test_simple_returns_known_values() -> None:
    prices = pd.Series([100.0, 110.0, 99.0])
    result = simple_returns(prices)
    # 110/100 - 1 = 0.10 ; 99/110 - 1 = -0.10
    np.testing.assert_allclose(result.iloc[1:].to_numpy(), [0.10, -0.10])


def test_simple_returns_first_value_is_nan_and_length_preserved() -> None:
    prices = pd.Series([50.0, 51.0, 52.0, 53.0])
    result = simple_returns(prices)
    assert len(result) == len(prices)
    assert np.isnan(result.iloc[0])


@pytest.mark.parametrize("bad_prices", [[100.0, 0.0, 101.0], [100.0, -5.0], [100.0, np.nan]])
def test_simple_returns_rejects_invalid_prices(bad_prices: list[float]) -> None:
    with pytest.raises(ValueError):
        simple_returns(pd.Series(bad_prices))
