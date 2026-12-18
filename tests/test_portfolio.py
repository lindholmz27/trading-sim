import pytest

from tradesim.engine.orders import Fill
from tradesim.engine.portfolio import Portfolio


def trade(portfolio, side, qty, price, time, commission=0, fee=0):
    fill = Fill(str(time), "ABC", side, qty, price, commission, fee, time)
    portfolio.apply_fill(fill, {"timestamp": time})


@pytest.fixture
def portfolio():
    account = Portfolio(10_000)
    trade(account, "buy", 10, 100, 1)
    trade(account, "buy", 10, 110, 2)
    return account


def test_average_cost(portfolio):
    pos = portfolio.positions["ABC"]
    assert (pos.qty, pos.avg_cost, pos.opened_at) == (20, 105, 1)
    assert portfolio.buying_power == portfolio.cash == 7900


def test_partial_sell_with_costs(portfolio):
    trade(portfolio, "sell", 10, 120, 3, commission=2, fee=0.5)
    closed, = portfolio.closed_trades
    assert (closed.entry_time, closed.exit_time, closed.qty) == (1, 3, 10)
    assert closed.gross_pnl == 150
    assert closed.costs == 2.5
    assert closed.net_pnl == portfolio.realized_pnl == 147.5
    assert portfolio.cash == 9097.5
    pos = portfolio.positions["ABC"]
    assert (pos.qty, pos.avg_cost, pos.opened_at) == (10, 105, 1)


def test_full_close(portfolio):
    trade(portfolio, "sell", 10, 120, 3)
    trade(portfolio, "sell", 10, 100, 4)
    assert not portfolio.positions
    assert [t.net_pnl for t in portfolio.closed_trades] == [150, -50]
    assert portfolio.realized_pnl == 100
    assert portfolio.cash == 10_100


def test_unrealized_pnl_and_equity(portfolio):
    assert portfolio.unrealized_pnl({"ABC": 115}) == 200
    assert portfolio.equity({"ABC": 115}) == 10_200


def test_flip_to_short_and_cover(portfolio):
    trade(portfolio, "sell", 25, 110, 3)
    pos = portfolio.positions["ABC"]
    assert (pos.qty, pos.avg_cost, pos.opened_at) == (-5, 110, 3)
    assert portfolio.unrealized_pnl({"ABC": 100}) == 50
    trade(portfolio, "buy", 5, 100, 4)
    assert portfolio.closed_trades[-1].entry_time == 3
    assert portfolio.realized_pnl == 150
    assert portfolio.cash == 10_150
    assert not portfolio.positions
