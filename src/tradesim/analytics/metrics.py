from math import sqrt

import numpy as np
import pandas as pd


def compute_metrics(closed_trades: list, equity_curve: "pd.Series", oos_start) -> dict:
    # Without a split, in_sample covers the full run and out_of_sample is None.
    equity = equity_curve.set_axis(pd.to_datetime(equity_curve.index, utc=True))
    if oos_start is None:
        return {"in_sample": _period_metrics(closed_trades, equity), "out_of_sample": None}

    boundary = pd.to_datetime(oos_start, utc=True)
    before, after = [], []
    for trade in closed_trades:
        if pd.to_datetime(trade.exit_time, utc=True) >= boundary:
            after.append(trade)
        else:
            before.append(trade)

    mask = equity.index >= boundary
    fallback = equity.iloc[0] if len(equity) else 0.0
    return {
        "in_sample": _period_metrics(before, equity[~mask], fallback),
        "out_of_sample": _period_metrics(after, equity[mask]),
    }


def _exposure_pct(trades: list, index: pd.DatetimeIndex) -> float:
    # Approximate exposure by the union of inclusive closed-trade intervals.
    if not trades or index.empty:
        return 0.0
    occupied = np.zeros(len(index), dtype=bool)
    for trade in trades:
        start = index.searchsorted(pd.to_datetime(trade.entry_time, utc=True))
        stop = index.searchsorted(pd.to_datetime(trade.exit_time, utc=True), side="right")
        occupied[start:stop] = True
    return float(occupied.mean() * 100)


def _period_metrics(trades: list, equity: pd.Series, fallback=0.0) -> dict:
    pnl = [float(t.net_pnl) for t in trades]
    wins = [p for p in pnl if p > 0]
    losses = [p for p in pnl if p < 0]
    avg_win = sum(wins) / len(wins) if wins else 0.0
    largest_loss = min(losses, default=0.0)
    profit_factor = sum(wins) / abs(sum(losses)) if losses else float("inf") if wins else 0.0
    start = equity.iloc[0] if len(equity) else fallback

    # net_pnl/gross_pnl are derived from the equity curve (cash + market value of any
    # still-open position), not just closed_trades: a strategy that ends the period with
    # an open position (buy-and-hold always does) would otherwise always report net_pnl=0,
    # even though real money was made or lost. The equity delta already reflects every
    # cost paid (entry and exit), so it's the correct "net P&L after costs" for the period.
    # gross_pnl approximates the pre-cost figure by adding back only the exit-side costs we
    # can see on closed trades (entry-side costs aren't separately tracked); with the
    # project's current zero-cost defaults this equals net_pnl exactly.
    end = float(equity.iloc[-1]) if len(equity) else float(start)
    net = end - float(start) if pd.notna(start) else sum(pnl, 0.0)
    gross = net + sum(float(t.costs) for t in trades)

    peak = equity.cummax()
    drawdown = (equity - peak) / peak.replace(0, np.nan)
    timestamps = equity.index.to_series()
    last_peak = timestamps.where(equity.eq(peak)).ffill()
    duration = (timestamps - last_peak).dt.days

    returns = equity.pct_change(fill_method=None).replace([np.inf, -np.inf], np.nan).dropna()
    mean = float(returns.mean()) if len(returns) else 0.0
    volatility = returns.std()
    downside = returns[returns < 0].std()

    return {
        "net_pnl": net,
        "gross_pnl": gross,
        "return_pct": net / float(start) * 100 if pd.notna(start) and start else 0.0,
        "trades": len(trades),
        "win_rate": len(wins) / len(trades) if trades else 0.0,
        "avg_win": avg_win,
        "avg_loss": sum(losses) / len(losses) if losses else 0.0,
        "expectancy": sum(pnl, 0.0) / len(trades) if trades else 0.0,
        "profit_factor": profit_factor,
        "max_drawdown_pct": abs(float(drawdown.fillna(0).min())) * 100 if len(equity) else 0.0,
        "max_drawdown_duration_days": int(duration.fillna(0).max()) if len(equity) else 0,
        "sharpe": mean / float(volatility) * sqrt(252) if volatility > 0 else 0.0,
        "sortino": mean / float(downside) * sqrt(252) if downside > 0 else 0.0,
        "largest_loss": largest_loss,
        "avg_wins_erased_by_largest_loss": abs(largest_loss) / avg_win if avg_win else 0.0,
        "exposure_pct": _exposure_pct(trades, equity.index),
    }
