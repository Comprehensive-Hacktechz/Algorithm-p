"""Technical indicators used by the example trading strategy."""

from collections.abc import Sequence
import math


def moving_average(prices: Sequence[float], window: int) -> list[float | None]:
    """Return a simple moving average, with null values while warm-up is incomplete."""
    if isinstance(window, bool) or not isinstance(window, int) or window < 1:
        raise ValueError("window must be a positive integer")

    values = list(prices)
    if not values:
        return []

    for price in values:
        if not isinstance(price, (int, float)) or isinstance(price, bool):
            raise TypeError("prices must contain only numbers")
        if not math.isfinite(price):
            raise ValueError("prices must contain finite numbers")
        if price < 0:
            raise ValueError("prices must not be negative")

    result: list[float | None] = [None] * (window - 1)
    for index in range(window - 1, len(values)):
        result.append(sum(values[index - window + 1 : index + 1]) / window)
    return result


def moving_average_crossover_signals(
    prices: Sequence[float],
    fast_window: int = 5,
    slow_window: int = 20,
) -> list[int]:
    """Return 1 for bullish crosses, -1 for bearish crosses, and 0 otherwise."""
    if fast_window >= slow_window:
        raise ValueError("fast_window must be smaller than slow_window")

    fast = moving_average(prices, fast_window)
    slow = moving_average(prices, slow_window)
    signals = [0] * len(prices)

    previous_relation: int | None = None
    for index in range(len(prices)):
        if fast[index] is None or slow[index] is None:
            continue
        relation = 1 if fast[index] > slow[index] else -1 if fast[index] < slow[index] else 0
        if previous_relation is not None and previous_relation <= 0 < relation:
            signals[index] = 1
        elif previous_relation is not None and previous_relation >= 0 > relation:
            signals[index] = -1
        previous_relation = relation

    return signals
