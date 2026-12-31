"""Pure trading algorithms and portable device commands."""

from dataclasses import dataclass
from enum import Enum
import math
from typing import Iterable


class Side(str, Enum):
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"


@dataclass(frozen=True)
class MarketSnapshot:
    symbol: str
    price: float
    quantity: float = 0.0


@dataclass(frozen=True)
class Decision:
    side: Side
    symbol: str
    quantity: float
    reason: str

    def as_dict(self) -> dict:
        return {
            "side": self.side.value,
            "symbol": self.symbol,
            "quantity": self.quantity,
            "reason": self.reason,
        }


@dataclass(frozen=True)
class HardwareCommand:
    action: str
    payload: dict

    def as_json(self) -> str:
        import json

        return json.dumps({"action": self.action, "payload": self.payload})


class TradingEngine:
    """EMA crossover engine with fixed-risk position sizing."""

    def __init__(
        self,
        short_period: int = 3,
        long_period: int = 5,
        capital: float = 10_000.0,
        risk_percent: float = 1.0,
        stop_loss_percent: float = 2.0,
    ) -> None:
        if not math.isfinite(capital) or capital <= 0:
            raise ValueError("capital must be a finite positive number")
        if not math.isfinite(risk_percent) or risk_percent <= 0 or risk_percent > 100:
            raise ValueError("risk_percent must be between 0 and 100")
        if (
            not math.isfinite(stop_loss_percent)
            or stop_loss_percent <= 0
            or stop_loss_percent > 100
        ):
            raise ValueError("stop_loss_percent must be between 0 and 100")
        if short_period < 1:
            raise ValueError("short_period must be at least 1")
        if long_period <= short_period:
            raise ValueError("long_period must be greater than short_period")

        self.short_period = short_period
        self.long_period = long_period
        self.capital = float(capital)
        self.risk_percent = float(risk_percent)
        self.stop_loss_percent = float(stop_loss_percent)

    @staticmethod
    def ema(prices: Iterable[float], period: int) -> list[float]:
        values = [float(price) for price in prices]
        if not values:
            return []
        if period < 1:
            raise ValueError("period must be at least 1")

        multiplier = 2 / (period + 1)
        ema_values = [values[0]]
        for price in values[1:]:
            ema_values.append((price - ema_values[-1]) * multiplier + ema_values[-1])
        return ema_values

    def position_size(self, price: float) -> float:
        if not math.isfinite(price) or price <= 0:
            raise ValueError("price must be a finite positive number")
        risk_amount = self.capital * (self.risk_percent / 100)
        risk_per_share = price * (self.stop_loss_percent / 100)
        return max(0.0, risk_amount / risk_per_share)

    def decide(self, prices: Iterable[float], symbol: str = "ASSET") -> Decision:
        values = [float(price) for price in prices]
        if any(not math.isfinite(price) or price <= 0 for price in values):
            raise ValueError("prices must be finite positive numbers")
        if len(values) < self.long_period:
            return Decision(Side.HOLD, symbol, 0.0, "Insufficient price history")

        short_ema = self.ema(values, self.short_period)[-1]
        long_ema = self.ema(values, self.long_period)[-1]
        prior_short = self.ema(values[:-1], self.short_period)[-1]
        prior_long = self.ema(values[:-1], self.long_period)[-1]

        if prior_short <= prior_long and short_ema > long_ema:
            quantity = self.position_size(values[-1])
            return Decision(
                Side.BUY,
                symbol,
                round(quantity, 6),
                "Short EMA crossed above long EMA",
            )
        if prior_short >= prior_long and short_ema < long_ema:
            return Decision(Side.SELL, symbol, 0.0, "Short EMA crossed below long EMA")
        return Decision(Side.HOLD, symbol, 0.0, "No EMA crossover")

    def hardware_command(self, decision: Decision) -> HardwareCommand:
        led = "green" if decision.side == Side.BUY else (
            "red" if decision.side == Side.SELL else "blue"
        )
        return HardwareCommand(
            action="signal",
            payload={
                "side": decision.side.value,
                "symbol": decision.symbol,
                "quantity": decision.quantity,
                "led": led,
            },
        )
