import math

import pandas as pd
import pytest

from tradesim.engine.portfolio import Portfolio, Position
from tradesim.engine.run_logger import RunLogger
from tradesim.risk import RiskManager
from tradesim.strategies.base import Context
from tradesim.strategies.signal import Signal


@pytest.fixture
def manager():
    return RiskManager({
        "max_risk_per_trade_pct": 1,
        "max_position_size_pct": 20,
        "max_daily_loss_pct": 5,
        "max_total_drawdown_pct": 10,
        "max_open_positions": 2,
        "max_trades_per_day": 2,
    }, RunLogger())


@pytest.fixture
def portfolio():
    return Portfolio(starting_cash=10_000)


def evaluate(manager, portfolio, signal, price=100, day="2024-01-02"):
    bars = pd.DataFrame([{"timestamp": pd.Timestamp(day, tz="UTC"), "close": price}])
    context = Context(bars, bars.iloc[0], portfolio.positions, account=None)
    return manager.evaluate_signal(signal, context, portfolio)


def logged(manager, rule, event="rejection"):
    return any(
        record["event"] == event and record["rule"] == rule
        for record in manager.logger.records
    )


def test_stop_risk_sizing(manager, portfolio):
    order = evaluate(manager, portfolio, Signal("TEST", "buy", stop_price=97))
    assert order.qty == math.floor((10_000 * 1 / 100) / abs(100 - 97))
    assert order.type == "market"


def test_position_size_cap(manager, portfolio):
    order = evaluate(manager, portfolio, Signal("TEST", "buy", size_hint=0.8))
    assert order.qty == 20


def test_daily_loss_stops_until_next_day(manager, portfolio):
    portfolio.cash = 5_000
    portfolio.positions["TEST"] = Position("TEST", 50, 100)
    signal = Signal("TEST", "flat")
    assert evaluate(manager, portfolio, signal) is not None
    assert evaluate(manager, portfolio, signal, price=90) is None
    assert manager.day_stopped
    assert logged(manager, "max_daily_loss_pct")
    assert evaluate(manager, portfolio, signal) is None
    assert logged(manager, "halted_or_day_stopped")
    assert evaluate(manager, portfolio, signal, price=90, day="2024-01-03") is not None
    assert not manager.day_stopped


def test_total_drawdown_halts_across_days(manager, portfolio):
    signal = Signal("TEST", "buy")
    evaluate(manager, portfolio, signal)
    portfolio.cash = 9_000
    assert evaluate(manager, portfolio, signal, day="2024-01-03") is None
    assert manager.halted
    assert manager.halt_reason == "max_total_drawdown_pct breach"
    assert logged(manager, "max_total_drawdown_pct")
    assert logged(manager, "max_total_drawdown_pct", "risk_trigger")
    assert evaluate(manager, portfolio, signal, day="2024-01-04") is None


def test_max_open_positions(manager, portfolio):
    for symbol in ("AAA", "BBB"):
        portfolio.positions[symbol] = Position(symbol, 1, 100)
    assert evaluate(manager, portfolio, Signal("TEST", "buy")) is None
    assert logged(manager, "max_open_positions")


def test_daily_trade_limit_exempts_flat(manager, portfolio):
    portfolio.positions["AAA"] = Position("AAA", -3, 100)
    for symbol in ("BBB", "CCC"):
        assert evaluate(manager, portfolio, Signal(symbol, "buy")) is not None
    assert evaluate(manager, portfolio, Signal("TEST", "buy")) is None
    assert logged(manager, "max_trades_per_day")
    order = evaluate(manager, portfolio, Signal("AAA", "flat"))
    assert (order.side, order.qty) == ("buy", 3)
    assert manager.trades_today == 2
    assert evaluate(manager, portfolio, Signal("TEST", "buy"), day="2024-01-03")
    assert manager.trades_today == 1
