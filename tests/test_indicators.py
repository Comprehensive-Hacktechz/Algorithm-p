import math
import pytest

from algorithm_p.indicators import moving_average, moving_average_crossover_signals


def test_moving_average_waits_for_full_window():
    assert moving_average([10, 20, 30, 40], 3) == [None, None, 20.0, 30.0]


def test_moving_average_validates_window():
    with pytest.raises(ValueError):
        moving_average([1, 2, 3], 0)


def test_crossover_detects_bullish_and_bearish_signals():
    prices = [1, 1, 1, 5, 5, 1]
    signals = moving_average_crossover_signals(prices, fast_window=2, slow_window=3)
    assert 1 in signals
    assert -1 in signals


@pytest.mark.parametrize("invalid_price", [math.inf, math.nan, -1])
def test_moving_average_rejects_invalid_prices(invalid_price):
    with pytest.raises(ValueError):
        moving_average([10, invalid_price], 2)
