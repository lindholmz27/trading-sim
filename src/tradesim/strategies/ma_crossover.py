import pandas as pd

from .base import Strategy
from .signal import Signal


class MACrossoverStrategy(Strategy):
    id = "ma-crossover-example"
    timeframe = "1d"

    def on_bar(self, bar, context) -> list[Signal]:
        symbol = self.params["symbol"]
        fast_n = self.params["fast"]
        slow_n = self.params["slow"]
        closes = context.history()["close"]
        if len(closes) < slow_n + 1:
            return []

        fast = closes.rolling(fast_n).mean()
        slow = closes.rolling(slow_n).mean()
        prev_fast, prev_slow = fast.iloc[-2], slow.iloc[-2]
        curr_fast, curr_slow = fast.iloc[-1], slow.iloc[-1]
        if any(pd.isna(v) for v in (prev_fast, prev_slow, curr_fast, curr_slow)):
            return []

        if prev_fast <= prev_slow and curr_fast > curr_slow:
            reason = f"SMA{fast_n} crossed above SMA{slow_n}"
            return [Signal(symbol=symbol, side="buy", reason=reason)]
        if prev_fast >= prev_slow and curr_fast < curr_slow:
            reason = f"SMA{fast_n} crossed below SMA{slow_n}"
            return [Signal(symbol=symbol, side="flat", reason=reason)]
        return []


STRATEGY_CLASS = MACrossoverStrategy
