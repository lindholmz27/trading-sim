from types import SimpleNamespace
from unittest.mock import Mock

import pandas as pd
import pytest

from tradesim.data import alpaca_source
from tradesim.data.alpaca_source import TIMEFRAME_MAP, AlpacaDataSource

DATES = ["2023-01-03", "2023-01-04", "2023-01-05", "2023-01-06"]


def _bars(timestamps, closes):
    index = pd.MultiIndex.from_product(
        [["SYM"], pd.to_datetime(timestamps, utc=True)], names=["symbol", "timestamp"]
    )
    return pd.DataFrame(
        {"open": closes, "high": closes, "low": closes, "close": closes, "volume": 100},
        index=index,
    )


def _seed_cache(tmp_path):
    path = tmp_path / "SYM_1d.csv"
    _bars(DATES[:3], [10, 11, 12]).droplevel("symbol").to_csv(path)
    return path


class _FakeClient:
    def __init__(self, df):
        self.df = df
        self.timeframes = []

    def get_stock_bars(self, request):
        self.timeframes.append(request.timeframe)
        return SimpleNamespace(df=self.df)


def _stub_client(monkeypatch, df):
    client = _FakeClient(df)
    monkeypatch.setattr(AlpacaDataSource, "_get_client", lambda self: client)
    return client


@pytest.mark.parametrize("timeframe", ["1m", "5m", "15m", "1h", "1d"])
def test_timeframe_mapping(tmp_path, monkeypatch, timeframe):
    client = _stub_client(monkeypatch, _bars(DATES[:2], [10, 11]))
    AlpacaDataSource(tmp_path).get_bars("SYM", timeframe, DATES[0], DATES[1])
    (actual,) = client.timeframes
    assert (actual.unit_value, actual.amount_value) == TIMEFRAME_MAP[timeframe]


def test_merge_with_existing_cache_dedupes(tmp_path, monkeypatch):
    path = _seed_cache(tmp_path)
    _stub_client(monkeypatch, _bars(DATES[1:][::-1], [23, 22, 21]))
    AlpacaDataSource(tmp_path).get_bars("SYM", "1d", DATES[0], DATES[-1])

    cached = pd.read_csv(path, parse_dates=["timestamp"])
    assert cached.timestamp.is_unique
    assert cached.timestamp.is_monotonic_increasing
    assert cached.timestamp.tolist() == pd.to_datetime(DATES, utc=True).tolist()
    assert cached.close.tolist() == [10, 21, 22, 23]


def test_cache_hit_never_calls_client(tmp_path, monkeypatch):
    _seed_cache(tmp_path)
    monkeypatch.delenv("ALPACA_API_KEY_ID", raising=False)
    monkeypatch.delenv("ALPACA_API_SECRET_KEY", raising=False)
    get_client = Mock(side_effect=AssertionError("should not be called"))
    monkeypatch.setattr(AlpacaDataSource, "_get_client", get_client)

    bars = AlpacaDataSource(tmp_path).get_bars("SYM", "1d", DATES[1], DATES[2])
    get_client.assert_not_called()
    assert bars.close.tolist() == [11, 12]


def test_no_data_raises_clear_error(tmp_path, monkeypatch):
    _stub_client(monkeypatch, pd.DataFrame())
    with pytest.raises(ValueError) as exc:
        AlpacaDataSource(tmp_path).get_bars("SYM", "1d", DATES[0], DATES[1])
    assert str(exc.value) == (
        f"Alpaca returned no data for SYM 1d between {DATES[0]} and {DATES[1]}; "
        "check the symbol and date range."
    )


def test_keys_never_logged(tmp_path, monkeypatch, capsys, caplog):
    monkeypatch.setenv("ALPACA_API_KEY_ID", "fake-key-id")
    monkeypatch.setenv("ALPACA_API_SECRET_KEY", "fake-secret")

    class FakeHistoricalClient(_FakeClient):
        def __init__(self, key_id, secret_key):
            assert (key_id, secret_key) == ("fake-key-id", "fake-secret")
            super().__init__(_bars(DATES[:2], [10, 11]))

    monkeypatch.setattr(alpaca_source, "StockHistoricalDataClient", FakeHistoricalClient)
    with caplog.at_level("DEBUG"):
        AlpacaDataSource(tmp_path).get_bars("SYM", "1d", DATES[0], DATES[1])
    captured = capsys.readouterr()
    output = captured.out + captured.err + caplog.text
    assert "fake-key-id" not in output
    assert "fake-secret" not in output
