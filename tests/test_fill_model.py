import pytest

from tradesim.engine.fill_model import FillModel
from tradesim.engine.orders import Fill, Order


@pytest.fixture
def model():
    return FillModel(
        {
            "market_order_half_spread_bps": 3,
            "market_order_slippage_bps": 7,
            "limit_fill_requires_trade_through": True,
        },
        {
            "commission_per_share": 0.02,
            "commission_per_trade": 1.25,
            "regulatory_fee_per_share": 0.005,
        },
    )


@pytest.fixture
def bar():
    return dict(open=200, high=205, low=195, close=202, timestamp="2025-01-02")


@pytest.mark.parametrize("side, expected", [("buy", 200.2), ("sell", 199.8)])
def test_market_price(model, bar, side, expected):
    fill = model.fill_market(Order("1", "ABC", side, "market", 100), bar)
    assert fill.price == pytest.approx(expected)
    assert fill.timestamp == bar["timestamp"]
    assert (fill.commission, fill.regulatory_fee) == (3.25, 0.5)


@pytest.mark.parametrize("side, extreme, beyond", [("buy", "low", 194), ("sell", "high", 206)])
def test_limit_trade_through(model, bar, side, extreme, beyond):
    limit = bar[extreme]
    order = Order("2", "ABC", side, "limit", 100, limit_price=limit)
    assert model.try_fill_limit(order, bar) is None
    fill = model.try_fill_limit(order, {**bar, extreme: beyond})
    assert fill == Fill("2", "ABC", side, 100, limit, 3.25, 0.5, bar["timestamp"])
    model.fill_model_cfg["limit_fill_requires_trade_through"] = False
    assert model.try_fill_limit(order, bar) == fill


def test_commission_and_fees(model):
    assert model.commission_and_fees(100, model.costs_cfg) == (3.25, 0.5)
