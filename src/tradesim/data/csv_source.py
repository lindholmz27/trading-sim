from pathlib import Path

import pandas as pd

from .base import DataSource


class CSVDataSource(DataSource):
    """Read locally cached OHLCV bars."""

    SUPPORTED_TIMEFRAMES = {"1m", "5m", "15m", "1h", "1d"}

    def __init__(self, cache_dir: Path):
        self.cache_dir = Path(cache_dir)

    def get_bars(self, symbol: str, timeframe: str, start, end) -> pd.DataFrame:
        """Return cached bars within the inclusive UTC interval."""
        file = self.cache_dir / f"{symbol}_{timeframe}.csv"
        if not file.exists():
            raise FileNotFoundError(f"No cached data for {symbol} {timeframe} at {file}")

        columns = ["timestamp", "open", "high", "low", "close", "volume"]
        bars = pd.read_csv(file, usecols=columns)
        bars["timestamp"] = pd.to_datetime(bars["timestamp"], utc=True)
        start = pd.to_datetime(start, utc=True)
        end = pd.to_datetime(end, utc=True)
        selected = bars.loc[bars["timestamp"].between(start, end), columns]
        return selected.sort_values("timestamp").reset_index(drop=True)

    def stream_bars(self, symbols: list[str], timeframe: str):
        raise NotImplementedError("live streaming is Phase 4")
