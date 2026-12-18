from abc import ABC, abstractmethod

import pandas as pd


# Future providers should use split- and dividend-adjusted data for backtests.
# The CSV adapter reads prices as-is.
class DataSource(ABC):
    """Common interface for market data providers."""

    @abstractmethod
    def get_bars(self, symbol: str, timeframe: str, start, end) -> pd.DataFrame:
        """Return timestamp, open, high, low, close, volume in ascending UTC timestamp order."""

    @abstractmethod
    def stream_bars(self, symbols: list[str], timeframe: str):
        """Stream live bars for the requested symbols."""
        raise NotImplementedError("live streaming is Phase 4")
