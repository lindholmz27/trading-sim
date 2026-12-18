from dataclasses import dataclass

import pandas as pd

from ..brokers.base import AccountState
from ..strategies.base import Context
from .orders import Fill


@dataclass
class RunResult:
    closed_trades: list
    equity_curve: pd.Series
    halted: bool
    halt_reason: str | None


class BacktestEngine:
    def __init__(self, strategy, bars: pd.DataFrame, broker, risk_manager, portfolio, logger, settings: dict):
        self.strategy = strategy
        self.bars = bars.sort_values("timestamp", kind="stable")
        self.broker = broker
        self.risk_manager = risk_manager
        self.portfolio = portfolio
        self.logger = logger
        self.settings = settings

    def run(self) -> RunResult:
        equity_points = []
        halted = False
        halt_reason = None
        force_close = self.settings.get("day_trading", {}).get("force_close_before_session_end", False)
        intraday_timeframes = {"1m", "5m", "15m", "1h"}
        for i in range(len(self.bars)):
            bar = self.bars.iloc[i]
            close = bar["close"]
            context = Context(
                bars=self.bars.iloc[: i + 1],
                current_bar=bar,
                positions=self.portfolio.positions,
                account=self._account_state(close),
            )
            if i == 0:
                self.strategy.on_start(context)

            self.broker.process_bar(bar)
            context.account = self._account_state(close)
            if not self.risk_manager.halted:
                for signal in self.strategy.on_bar(bar, context):
                    self.logger.record(
                        "signal", symbol=signal.symbol, side=signal.side, reason=signal.reason
                    )
                    order = self.risk_manager.evaluate_signal(signal, context, self.portfolio)
                    if order is not None:
                        self.broker.submit_order(order)
                        self.logger.record(
                            "order", symbol=order.symbol, side=order.side, qty=order.qty, type=order.type
                        )

            timestamp = bar["timestamp"]
            if i == len(self.bars) - 1 or (
                pd.Timestamp(self.bars.iloc[i + 1]["timestamp"]).date()
                != pd.Timestamp(timestamp).date()
            ):
                self.strategy.on_end_of_day(context)
                if force_close and self.strategy.timeframe in intraday_timeframes:
                    self._force_close(bar, i)

            equity_points.append((timestamp, self._equity(close)))
            if self.risk_manager.halted:
                from ..risk.kill_switch import kill_switch

                halted = True
                halt_reason = self.risk_manager.halt_reason
                kill_switch(
                    self.portfolio, self.broker, self.logger, bar,
                    halt_reason or "max_total_drawdown breach",
                )
                break

        curve = pd.Series(
            [e for _, e in equity_points],
            index=[t for t, _ in equity_points],
            name="equity",
            dtype=float,
        )
        return RunResult(self.portfolio.closed_trades, curve, halted, halt_reason)

    def _force_close(self, bar, i: int) -> None:
        for symbol, position in list(self.portfolio.positions.items()):
            if position.qty == 0:
                continue
            side = "sell" if position.qty > 0 else "buy"
            qty = abs(position.qty)
            model = self.broker.fill_model
            commission, fee = model.commission_and_fees(qty, model.costs_cfg)
            fill = Fill(
                order_id=f"force-close-{symbol}-{i}",
                symbol=symbol,
                side=side,
                qty=qty,
                price=bar["close"],
                commission=commission,
                regulatory_fee=fee,
                timestamp=bar["timestamp"],
            )
            self.portfolio.apply_fill(fill, bar)
            self.logger.record(
                "fill", symbol=symbol, side=side, qty=qty, price=fill.price,
                reason="force_close_before_session_end",
            )

    def _equity(self, close: float) -> float:
        # Each run tracks a single symbol.
        return self.portfolio.equity({symbol: close for symbol in self.portfolio.positions})

    def _account_state(self, close: float) -> AccountState:
        return AccountState(
            cash=self.portfolio.cash,
            equity=self._equity(close),
            buying_power=self.portfolio.buying_power,
        )
