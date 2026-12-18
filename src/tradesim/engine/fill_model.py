from .orders import Fill, Order


class FillModel:
    # The broker activates triggered stops as market or limit orders on the next bar.
    def __init__(self, fill_model_cfg: dict, costs_cfg: dict):
        self.fill_model_cfg = fill_model_cfg
        self.costs_cfg = costs_cfg

    def fill_market(self, order: Order, next_bar) -> Fill:
        bps = (
            self.fill_model_cfg["market_order_half_spread_bps"]
            + self.fill_model_cfg["market_order_slippage_bps"]
        )
        direction = 1 if order.side == "buy" else -1
        price = next_bar["open"] * (1 + direction * bps / 10_000)
        return self._fill(order, price, next_bar["timestamp"])

    def try_fill_limit(self, order: Order, bar) -> Fill | None:
        limit = order.limit_price
        if limit is None:
            raise ValueError("Limit order requires a limit price")
        strict = self.fill_model_cfg.get("limit_fill_requires_trade_through", True)
        if order.side == "buy":
            eligible = bar["low"] < limit if strict else bar["low"] <= limit
        else:
            eligible = bar["high"] > limit if strict else bar["high"] >= limit
        return self._fill(order, limit, bar["timestamp"]) if eligible else None

    def _fill(self, order: Order, price: float, timestamp: object) -> Fill:
        commission, fee = self.commission_and_fees(order.qty, self.costs_cfg)
        return Fill(order.id, order.symbol, order.side, order.qty, price, commission, fee, timestamp)

    def commission_and_fees(self, qty: float, costs_cfg: dict) -> tuple[float, float]:
        # Assume symmetric costs for buys and sells this phase. All default to zero.
        commission = qty * costs_cfg["commission_per_share"] + costs_cfg["commission_per_trade"]
        return commission, qty * costs_cfg["regulatory_fee_per_share"]
