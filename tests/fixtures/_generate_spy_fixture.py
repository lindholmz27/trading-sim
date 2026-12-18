from pathlib import Path

import numpy as np
import pandas as pd


def generate_bars() -> pd.DataFrame:
    """Generate synthetic weekday bars with an uptrend, drawdown, and recovery."""
    rng = np.random.default_rng(42)
    dates = pd.bdate_range("2022-01-03", "2023-12-29", tz="UTC")
    segments = [(0.0012, 0.003), (-0.0011, 0.003), (0.0016, 0.001)]
    previous = 400.0
    rows = []
    for i, date in enumerate(dates):
        mean, std = segments[3 * i // len(dates)]
        close = previous * (1 + rng.normal(mean, std))
        opening = previous if i == 0 else previous * (1 + rng.normal(0, 0.001))
        high = max(opening, close) * (1 + rng.uniform(0, 0.003))
        low = min(opening, close) * (1 - rng.uniform(0, 0.003))
        volume = rng.integers(40_000_000, 120_000_001)
        rows.append((date.strftime("%Y-%m-%dT00:00:00Z"), opening, high, low, close, volume))
        previous = close

    columns = ["timestamp", "open", "high", "low", "close", "volume"]
    return pd.DataFrame(rows, columns=columns).round(2)


if __name__ == "__main__":
    bars = generate_bars()
    bars.to_csv(Path(__file__).parent / "SPY_1d.csv", index=False, float_format="%.2f")
    close = bars["close"]
    print(f"Rows: {len(bars)}")
    print(f"Range: {bars.timestamp.iloc[0]} to {bars.timestamp.iloc[-1]}")
    print(f"Min close: {close.min():.2f}, max close: {close.max():.2f}")
    print(f"Max drawdown: {(1 - close / close.cummax()).max():.2%}")
