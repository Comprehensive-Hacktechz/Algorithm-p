import math
import pytest

from algorithm_p.backtest import backtest_moving_average


def test_backtest_is_deterministic_and_never_starts_negative():
    result = backtest_moving_average([10] * 10 + [20] * 10, fast_window=2, slow_window=4)
    assert result.initial_cash == 10_000
    assert result.final_value >= 0
    assert len(result.equity_curve) == 20
    assert all(value >= 0 for value in result.equity_curve)


def test_empty_backtest_returns_initial_cash():
    result = backtest_moving_average([], fast_window=2, slow_window=4)
    assert result.final_value == result.initial_cash
    assert result.return_pct == 0


@pytest.mark.parametrize("invalid_price", [math.inf, math.nan, -1])
def test_backtest_rejects_invalid_prices(invalid_price):
    with pytest.raises(ValueError):
        backtest_moving_average([10, invalid_price], fast_window=2, slow_window=3)
