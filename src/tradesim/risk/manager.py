import math
from uuid import uuid4

import pandas as pd

from ..engine.orders import Order


class RiskManager:
    def __init__(self, risk_cfg: dict, logger):
        self.risk_cfg = risk_cfg
        self.logger = logger
        self.trades_today = 0
        self._current_day = None
        self.equity_at_day_start = None
        self.peak_equity = None
        self.day_stopped = False
        self.halted = False
        self.halt_reason = None

    def evaluate_signal(self, signal, context, portfolio) -> Order | None:
        cfg = self.risk_cfg
        bar = context.current_bar
        price = bar["close"]
        prices = {sym: pos.avg_cost for sym, pos in portfolio.positions.items()}
        prices[signal.symbol] = price
        equity = portfolio.equity(prices)

        day = pd.Timestamp(bar["timestamp"]).date()
        if day != self._current_day:
            self._current_day = day
            self.trades_today = 0
            self.day_stopped = False
            self.equity_at_day_start = equity
        if self.peak_equity is None or equity > self.peak_equity:
            self.peak_equity = equity

        def reject(rule: str, reason: str) -> None:
            self.logger.record(
                "rejection", rule=rule, symbol=signal.symbol, side=signal.side, reason=reason
            )

        if self.halted or self.day_stopped:
            return reject("halted_or_day_stopped", self.halt_reason or "Daily trading stopped")

        position = portfolio.positions.get(signal.symbol)
        held = position.qty if position else 0
        is_opening = signal.side in ("buy", "sell") and held == 0
        if is_opening:
            count = sum(pos.qty != 0 for pos in portfolio.positions.values())
            if count >= cfg["max_open_positions"]:
                return reject("max_open_positions", "Open position limit reached")
            if self.trades_today >= cfg["max_trades_per_day"]:
                return reject("max_trades_per_day", "Daily trade limit reached")

        if signal.side == "flat":
            if not held:
                return None
            qty = abs(held)
            side = "sell" if held > 0 else "buy"
        else:
            side = signal.side
            if price <= 0:
                return reject("invalid_price", "Sizing requires a positive price")
            if signal.stop_price is not None:
                distance = abs(price - signal.stop_price)
                if distance == 0:
                    return reject("invalid_stop", "Stop equals the reference price")
                qty = math.floor(equity * cfg["max_risk_per_trade_pct"] / 100 / distance)
            else:
                cap = cfg["max_position_size_pct"] / 100
                fraction = cap if signal.size_hint is None else min(signal.size_hint, cap)
                qty = math.floor(equity * fraction / price)
            qty = min(qty, math.floor(portfolio.buying_power / price))
            if qty <= 0:
                return None

        start = self.equity_at_day_start
        if start > 0 and (equity - start) / start <= -cfg["max_daily_loss_pct"] / 100:
            self.day_stopped = True
            return reject("max_daily_loss_pct", "Daily loss limit reached")

        peak = self.peak_equity
        if peak > 0 and (equity - peak) / peak <= -cfg["max_total_drawdown_pct"] / 100:
            self.halted = True
            self.halt_reason = "max_total_drawdown_pct breach"
            reject("max_total_drawdown_pct", self.halt_reason)
            self.logger.record(
                "risk_trigger", rule="max_total_drawdown_pct", symbol=signal.symbol,
                reason=self.halt_reason, equity=equity, peak_equity=peak,
            )
            return None

        if is_opening:
            self.trades_today += 1
        return Order(
            id=f"order-{uuid4()}", symbol=signal.symbol, side=side, type="market",
            qty=qty, reason=signal.reason,
        )
