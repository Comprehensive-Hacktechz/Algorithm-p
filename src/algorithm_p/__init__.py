"""Dependency-free building blocks for algorithmic trading strategies."""

from .backtest import BacktestResult, Trade, backtest_moving_average
from .engine import Decision, HardwareCommand, MarketSnapshot, TradingEngine
from .indicators import moving_average, moving_average_crossover_signals

__all__ = [
    "BacktestResult",
    "Decision",
    "HardwareCommand",
    "MarketSnapshot",
    "Trade",
    "TradingEngine",
    "backtest_moving_average",
    "moving_average",
    "moving_average_crossover_signals",
]

__version__ = "0.1.0"
