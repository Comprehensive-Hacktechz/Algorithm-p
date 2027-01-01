import unittest

from algorithm_p.broker import InMemoryBroker
from algorithm_p.engine import MarketSnapshot, Side


class InMemoryBrokerTests(unittest.TestCase):
    def test_buy_then_sell_simulates_position(self):
        broker = InMemoryBroker()
        snapshot = MarketSnapshot(symbol="TEST", price=10)

        buy = broker.submit(snapshot, Side.BUY, 3)
        sell = broker.submit(snapshot, Side.SELL, 0)

        self.assertTrue(buy.accepted)
        self.assertEqual(broker.positions["TEST"], 0)
        self.assertEqual(sell.quantity, 3)

    def test_sell_without_position_is_rejected(self):
        broker = InMemoryBroker()
        snapshot = MarketSnapshot(symbol="TEST", price=10)

        result = broker.submit(snapshot, Side.SELL, 1)

        self.assertFalse(result.accepted)
        self.assertEqual(result.quantity, 0)

    def test_rejects_invalid_quantity(self):
        broker = InMemoryBroker()
        snapshot = MarketSnapshot(symbol="TEST", price=10)

        with self.assertRaises(ValueError):
            broker.submit(snapshot, Side.BUY, -1)


if __name__ == "__main__":
    unittest.main()
