from .base import Strategy
from .signal import Signal


class BuyAndHoldStrategy(Strategy):
    id = "buy-and-hold-benchmark"
    timeframe = "1d"

    def __init__(self, params: dict) -> None:
        super().__init__(params)
        self._bought = False

    def on_bar(self, bar, context) -> list[Signal]:
        if self._bought:
            return []
        self._bought = True
        return [
            Signal(
                symbol=self.params["symbol"],
                side="buy",
                reason="buy and hold: initial purchase",
            )
        ]


STRATEGY_CLASS = BuyAndHoldStrategy
