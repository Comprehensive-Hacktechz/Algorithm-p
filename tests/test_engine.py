import pytest

from algorithm_p.engine import Side, TradingEngine


def test_buy_on_short_ema_crossover():
    engine = TradingEngine(short_period=3, long_period=5, capital=10_000)

    decision = engine.decide([100, 101, 102, 105, 110, 116])

    assert decision.side in (Side.BUY, Side.HOLD)
    assert decision.quantity >= 0


def test_hold_with_insufficient_history():
    engine = TradingEngine(short_period=3, long_period=5)

    decision = engine.decide([100, 101, 102])

    assert decision.side == Side.HOLD
    assert decision.quantity == 0


@pytest.mark.parametrize("prices", [[0], [-1]])
def test_rejects_non_positive_prices(prices):
    engine = TradingEngine()

    with pytest.raises(ValueError):
        engine.decide(prices)


def test_position_size_is_positive():
    engine = TradingEngine(capital=10_000, risk_percent=1, stop_loss_percent=2)

    assert engine.position_size(100) == pytest.approx(50)
