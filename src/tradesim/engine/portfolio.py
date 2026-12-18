from dataclasses import dataclass

from .orders import Fill


@dataclass
class Position:
    symbol: str
    qty: float
    avg_cost: float
    opened_at: object = None


@dataclass
class ClosedTrade:
    symbol: str
    entry_time: object
    exit_time: object
    qty: float
    entry_price: float
    exit_price: float
    gross_pnl: float
    costs: float
    net_pnl: float


class Portfolio:
    def __init__(self, starting_cash: float):
        self.cash = starting_cash
        self.positions: dict[str, Position] = {}
        self.closed_trades: list[ClosedTrade] = []
        self.realized_pnl = 0.0

    def unrealized_pnl(self, prices: dict[str, float]) -> float:
        return sum(
            pos.qty * (prices.get(symbol, pos.avg_cost) - pos.avg_cost)
            for symbol, pos in self.positions.items()
        )

    def equity(self, prices: dict[str, float]) -> float:
        return self.cash + sum(
            pos.qty * prices[symbol] for symbol, pos in self.positions.items()
        )

    @property
    def buying_power(self) -> float:
        return self.cash

    def apply_fill(self, fill: Fill, bar) -> None:
        symbol = fill.symbol
        timestamp = bar["timestamp"]
        qty = fill.qty if fill.side == "buy" else -fill.qty
        costs = fill.commission + fill.regulatory_fee
        self.cash -= qty * fill.price + costs
        pos = self.positions.get(symbol)
        if pos is None or pos.qty == 0:
            if qty:
                self.positions[symbol] = Position(symbol, qty, fill.price, timestamp)
            return

        new_qty = pos.qty + qty
        if pos.qty * qty >= 0:
            pos.avg_cost = (pos.qty * pos.avg_cost + qty * fill.price) / new_qty
            pos.qty = new_qty
            return

        closed_qty = min(abs(pos.qty), abs(qty))
        direction = 1 if pos.qty > 0 else -1
        gross = closed_qty * (fill.price - pos.avg_cost) * direction
        self.closed_trades.append(
            ClosedTrade(
                symbol=symbol,
                entry_time=pos.opened_at,
                exit_time=timestamp,
                qty=closed_qty,
                entry_price=pos.avg_cost,
                exit_price=fill.price,
                gross_pnl=gross,
                costs=costs,
                net_pnl=gross - costs,
            )
        )
        self.realized_pnl += gross - costs
        if new_qty == 0:
            del self.positions[symbol]
        elif new_qty * direction < 0:
            self.positions[symbol] = Position(symbol, new_qty, fill.price, timestamp)
        else:
            pos.qty = new_qty
