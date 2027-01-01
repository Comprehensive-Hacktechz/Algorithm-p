"""A safe in-memory broker interface."""

from dataclasses import dataclass
import math

from .engine import MarketSnapshot, Side


@dataclass
class BrokerResult:
    accepted: bool
    side: Side
    symbol: str
    quantity: float
    message: str


class InMemoryBroker:
    def __init__(self) -> None:
        self.positions: dict[str, float] = {}
        self.orders: list[BrokerResult] = []

    def submit(self, snapshot: MarketSnapshot, side: Side, quantity: float) -> BrokerResult:
        if not math.isfinite(quantity) or quantity < 0:
            raise ValueError("quantity must be a finite non-negative number")
        if side == Side.HOLD:
            result = BrokerResult(True, side, snapshot.symbol, 0.0, "No order submitted")
        elif side == Side.BUY and quantity <= 0:
            result = BrokerResult(True, side, snapshot.symbol, 0.0, "No order submitted")
        elif side == Side.BUY:
            self.positions[snapshot.symbol] = (
                self.positions.get(snapshot.symbol, 0.0) + quantity
            )
            result = BrokerResult(True, side, snapshot.symbol, quantity, "Simulated buy")
        else:
            held = self.positions.get(snapshot.symbol, 0.0)
            if held <= 0:
                result = BrokerResult(False, side, snapshot.symbol, 0.0, "No position to sell")
            else:
                sold = held if quantity == 0 else min(quantity, held)
                self.positions[snapshot.symbol] = held - sold
                result = BrokerResult(True, side, snapshot.symbol, sold, "Simulated sell")
        self.orders.append(result)
        return result
