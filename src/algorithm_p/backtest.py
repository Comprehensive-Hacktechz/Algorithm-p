"""A compact, deterministic moving-average backtest."""

from dataclasses import dataclass
from collections.abc import Sequence
import math

from .indicators import moving_average_crossover_signals


@dataclass(frozen=True)
class Trade:
    index: int
    action: str
    price: float
    quantity: float


@dataclass(frozen=True)
class BacktestResult:
    initial_cash: float
    final_cash: float
    final_value: float
    return_pct: float
    trades: tuple[Trade, ...]
    equity_curve: tuple[float, ...]


def backtest_moving_average(
    prices: Sequence[float],
    fast_window: int = 5,
    slow_window: int = 20,
    initial_cash: float = 10_000.0,
    position_fraction: float = 1.0,
) -> BacktestResult:
    """Backtest an all-in/all-out moving-average crossover strategy."""
    if initial_cash <= 0:
        raise ValueError("initial_cash must be positive")
    if not 0 < position_fraction <= 1:
        raise ValueError("position_fraction must be greater than zero and at most one")

    values = list(prices)
    if not values:
        return BacktestResult(initial_cash, initial_cash, initial_cash, 0.0, (), ())
    if any(
        not isinstance(price, (int, float))
        or isinstance(price, bool)
        or not math.isfinite(price)
        or price <= 0
        for price in values
    ):
        raise ValueError("prices must contain positive numbers")

    signals = moving_average_crossover_signals(values, fast_window, slow_window)
    cash = float(initial_cash)
    quantity = 0.0
    trades: list[Trade] = []
    equity_curve: list[float] = []

    for index, (price, signal) in enumerate(zip(values, signals)):
        if signal == 1 and quantity == 0:
            investment = cash * position_fraction
            quantity = investment / price
            cash -= investment
            trades.append(Trade(index, "buy", price, quantity))
        elif signal == -1 and quantity > 0:
            proceeds = quantity * price
            cash += proceeds
            quantity = 0.0
            trades.append(Trade(index, "sell", price, proceeds / price))

        equity_curve.append(cash + quantity * price)

    final_value = cash + quantity * values[-1]
    return_pct = ((final_value - initial_cash) / initial_cash) * 100
    return BacktestResult(
        initial_cash=initial_cash,
        final_cash=cash,
        final_value=final_value,
        return_pct=return_pct,
        trades=tuple(trades),
        equity_curve=tuple(equity_curve),
    )
