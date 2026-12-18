from types import SimpleNamespace

import pandas as pd

from tradesim.engine.portfolio import Portfolio, Position
from tradesim.engine.run_logger import RunLogger
from tradesim.risk import kill_switch


class FreeFills:
    costs_cfg = {}

    def commission_and_fees(self, qty, costs_cfg):
        return 0.0, 0.0


def test_kill_switch_closes_long_and_short_and_logs_halt():
    portfolio = Portfolio(starting_cash=10_000)
    portfolio.positions["AAA"] = Position("AAA", 5, 90)
    portfolio.positions["BBB"] = Position("BBB", -2, 110)
    broker = SimpleNamespace(fill_model=FreeFills())
    logger = RunLogger()
    bar = {"close": 100, "timestamp": pd.Timestamp("2024-01-02T14:30:00Z")}

    kill_switch(portfolio, broker, logger, bar, reason="test halt")

    assert not portfolio.positions
    assert portfolio.cash == 10_300
    assert len(portfolio.closed_trades) == 2
    assert any(r["event"] == "halt" and r["reason"] == "test halt" for r in logger.records)
