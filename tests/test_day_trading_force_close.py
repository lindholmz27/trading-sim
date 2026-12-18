import pandas as pd
import pytest

from tradesim.brokers import AccountState, SimBroker
from tradesim.engine.engine import BacktestEngine
from tradesim.engine.fill_model import FillModel
from tradesim.engine.portfolio import Portfolio
from tradesim.engine.run_logger import RunLogger
from tradesim.risk import RiskManager
from tradesim.strategies.base import Strategy
from tradesim.strategies.signal import Signal


class IntradayStrategy(Strategy):
    id = "test-intraday"
    timeframe = "1m"

    def on_bar(self, bar, context):
        assert isinstance(context.account, AccountState)
        if len(context.bars) == 1:
            return [Signal("TEST", "buy")]
        return []


@pytest.mark.parametrize("force_close", [True, False])
def test_intraday_force_close(force_close):
    bars = pd.DataFrame({
        "timestamp": pd.date_range("2024-01-02T14:30:00Z", periods=5, freq="1min"),
        "open": 100.0,
        "high": 101.0,
        "low": 99.0,
        "close": 100.0,
        "volume": 1000,
    })
    portfolio = Portfolio(starting_cash=10_000)
    logger = RunLogger()
    model = FillModel(
        {"market_order_half_spread_bps": 0, "market_order_slippage_bps": 0},
        {"commission_per_share": 0, "commission_per_trade": 0, "regulatory_fee_per_share": 0},
    )
    broker = SimBroker(portfolio, model, logger)
    manager = RiskManager({
        "max_position_size_pct": 100,
        "max_risk_per_trade_pct": 100,
        "max_daily_loss_pct": 100,
        "max_total_drawdown_pct": 100,
        "max_open_positions": 10,
        "max_trades_per_day": 10,
    }, logger)
    engine = BacktestEngine(
        IntradayStrategy({}), bars, broker, manager, portfolio, logger,
        settings={"day_trading": {"force_close_before_session_end": force_close}},
    )

    result = engine.run()

    assert not result.halted
    if force_close:
        assert "TEST" not in portfolio.positions
        trade, = result.closed_trades
        assert trade.entry_time == bars.timestamp.iloc[1]
        assert trade.exit_time == bars.timestamp.iloc[-1]
    else:
        assert portfolio.positions["TEST"].qty == 100
        assert not result.closed_trades
