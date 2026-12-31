import math
import unittest

from algorithm_p.engine import Side, TradingEngine


class TradingEngineTests(unittest.TestCase):
    def test_buy_on_short_ema_crossover(self):
        engine = TradingEngine(short_period=2, long_period=3, capital=10_000)

        decision = engine.decide([10, 8, 7, 8, 10], symbol="TEST")

        self.assertEqual(decision.side, Side.BUY)
        self.assertEqual(decision.symbol, "TEST")
        self.assertGreater(decision.quantity, 0)

    def test_sell_on_short_ema_crossover(self):
        engine = TradingEngine(short_period=2, long_period=3)

        decision = engine.decide([5, 6, 7, 6, 4])

        self.assertEqual(decision.side, Side.SELL)

    def test_hold_with_insufficient_history(self):
        decision = TradingEngine(short_period=3, long_period=5).decide([100, 101, 102])

        self.assertEqual(decision.side, Side.HOLD)
        self.assertEqual(decision.quantity, 0)

    def test_rejects_non_positive_and_non_finite_prices(self):
        engine = TradingEngine()

        for price in (0, -1, math.inf, math.nan):
            with self.subTest(price=price), self.assertRaises(ValueError):
                engine.decide([price])

    def test_position_size_respects_fixed_risk(self):
        engine = TradingEngine(capital=10_000, risk_percent=1, stop_loss_percent=2)

        self.assertAlmostEqual(engine.position_size(100), 50)

    def test_rejects_invalid_risk_configuration(self):
        for options in (
            {"capital": math.inf},
            {"risk_percent": math.nan},
            {"stop_loss_percent": math.inf},
        ):
            with self.subTest(options=options), self.assertRaises(ValueError):
                TradingEngine(**options)


if __name__ == "__main__":
    unittest.main()
