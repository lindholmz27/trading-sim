from .base import AccountState, Broker


class SimBroker(Broker):
    def __init__(self, portfolio, fill_model, logger):
        self.portfolio = portfolio
        self.fill_model = fill_model
        self.logger = logger
        self._pending = []

    def submit_order(self, order) -> None:
        order.status = "pending"
        self._pending.append(order)
        self.logger.record(
            "order_submitted", order_id=order.id, symbol=order.symbol,
            side=order.side, qty=order.qty, type=order.type,
        )

    def cancel_order(self, order_id) -> None:
        self._pending = [order for order in self._pending if order.id != order_id]

    def process_bar(self, bar) -> None:
        still_pending = []
        for order in self._pending:
            if order.type == "limit":
                fill = self.fill_model.try_fill_limit(order, bar)
            else:
                # Stop and stop-limit orders use market fills until triggers are modeled.
                fill = self.fill_model.fill_market(order, bar)
            if fill is None:
                still_pending.append(order)
                continue
            order.status = "filled"
            self.portfolio.apply_fill(fill, bar)
            self.logger.record(
                "fill", order_id=order.id, symbol=fill.symbol, side=fill.side,
                qty=fill.qty, price=fill.price, commission=fill.commission,
                regulatory_fee=fill.regulatory_fee,
            )
        self._pending = still_pending

    def get_positions(self):
        return self.portfolio.positions

    def get_account(self) -> AccountState:
        # Without a current bar, approximate each price with its average cost.
        prices = {sym: pos.avg_cost for sym, pos in self.portfolio.positions.items()}
        return AccountState(
            cash=self.portfolio.cash,
            equity=self.portfolio.equity(prices),
            buying_power=self.portfolio.buying_power,
        )
