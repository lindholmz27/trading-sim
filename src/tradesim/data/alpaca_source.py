"""Alpaca REST data adapter with a local-CSV-cache-first design."""

import os
from pathlib import Path

import pandas as pd
from alpaca.data.enums import Adjustment
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
from dotenv import load_dotenv

from .base import DataSource
from .csv_source import CSVDataSource

TIMEFRAME_MAP = {
    "1m": (TimeFrameUnit.Minute, 1),
    "5m": (TimeFrameUnit.Minute, 5),
    "15m": (TimeFrameUnit.Minute, 15),
    "1h": (TimeFrameUnit.Hour, 1),
    "1d": (TimeFrameUnit.Day, 1),
}

CACHE_COLUMNS = ["timestamp", "open", "high", "low", "close", "volume"]


class AlpacaDataSource(DataSource):
    """Fetch bars from Alpaca's REST API, caching results as CSV via CSVDataSource.

    Cache-first: a request fully covered by the local cache never touches the
    network or requires API keys. Only a cache-miss fetch builds the SDK client
    (lazily, in _get_client) and reads ALPACA_API_KEY_ID / ALPACA_API_SECRET_KEY.
    """

    def __init__(self, cache_dir: Path):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._csv_source = CSVDataSource(self.cache_dir)
        self._client = None  # built lazily, only when a real network fetch is needed

    def _get_client(self):
        if self._client is not None:
            return self._client
        load_dotenv()
        key_id = os.environ.get("ALPACA_API_KEY_ID")
        secret_key = os.environ.get("ALPACA_API_SECRET_KEY")
        if not key_id:
            raise OSError("ALPACA_API_KEY_ID environment variable is not set")
        if not secret_key:
            raise OSError("ALPACA_API_SECRET_KEY environment variable is not set")
        self._client = StockHistoricalDataClient(key_id, secret_key)
        return self._client

    def get_bars(self, symbol: str, timeframe: str, start, end) -> pd.DataFrame:
        if timeframe not in TIMEFRAME_MAP:
            raise ValueError(
                f"Unsupported timeframe '{timeframe}'; expected one of {sorted(TIMEFRAME_MAP)}"
            )

        cache_file = self.cache_dir / f"{symbol}_{timeframe}.csv"
        start_ts = pd.to_datetime(start, utc=True)
        end_ts = pd.to_datetime(end, utc=True)

        if cache_file.exists():
            cached_ts = pd.to_datetime(
                pd.read_csv(cache_file, usecols=["timestamp"])["timestamp"], utc=True
            )
            if len(cached_ts) and cached_ts.min() <= start_ts and cached_ts.max() >= end_ts:
                # Cache already fully covers the requested range - skip the network entirely.
                return self._csv_source.get_bars(symbol, timeframe, start, end)

        unit, amount = TIMEFRAME_MAP[timeframe]
        tf = TimeFrame(amount, unit)
        client = self._get_client()
        request = StockBarsRequest(
            symbol_or_symbols=symbol,
            timeframe=tf,
            start=start,
            end=end,
            # Split- and dividend-adjusted, per base.py's "Future providers should use
            # split- and dividend-adjusted data for backtests" guidance.
            adjustment=Adjustment.ALL,
        )
        try:
            response = client.get_stock_bars(request)
            fetched = response.df
        except Exception as err:
            # Keep SDK request details out of the ValueError message.
            raise ValueError(
                f"Alpaca returned no data for {symbol} {timeframe} between {start} and {end}; "
                f"check the symbol and date range."
            ) from err

        if fetched is None or fetched.empty:
            raise ValueError(
                f"Alpaca returned no data for {symbol} {timeframe} between {start} and {end}; "
                f"check the symbol and date range."
            )

        # The SDK returns a MultiIndex (symbol, timestamp) DataFrame.
        fetched = fetched.xs(symbol, level=0).reset_index()[CACHE_COLUMNS]
        fetched["timestamp"] = pd.to_datetime(fetched["timestamp"], utc=True)

        if cache_file.exists():
            existing = pd.read_csv(cache_file, usecols=CACHE_COLUMNS)
            existing["timestamp"] = pd.to_datetime(existing["timestamp"], utc=True)
            combined = pd.concat([existing, fetched], ignore_index=True)
        else:
            combined = fetched

        combined = (
            combined.drop_duplicates(subset="timestamp", keep="last")
            .sort_values("timestamp")
            .reset_index(drop=True)
        )
        combined.to_csv(cache_file, index=False, columns=CACHE_COLUMNS)

        return self._csv_source.get_bars(symbol, timeframe, start, end)

    def stream_bars(self, symbols: list[str], timeframe: str):
        raise NotImplementedError("live streaming is Phase 4")
