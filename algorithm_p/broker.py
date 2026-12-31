"""A safe in-memory broker interface."""

from dataclasses import dataclass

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
        if side == Side.HOLD or quantity <= 0:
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
                self.positions[snapshot.symbol] = 0.0
                result = BrokerResult(True, side, snapshot.symbol, held, "Simulated sell")
        self.orders.append(result)
        return result
