from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _save_chart(series: pd.Series, path, title: str, ylabel: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots()
    try:
        ax.plot(series.index, series.values)
        ax.set(title=title, xlabel="Time", ylabel=ylabel)
        ax.grid(True)
        fig.autofmt_xdate()
        fig.tight_layout()
        fig.savefig(path)
    finally:
        plt.close(fig)


def save_equity_curve_chart(equity_curve: "pd.Series", path) -> None:
    _save_chart(equity_curve, path, "Equity Curve", "Equity")


def save_drawdown_chart(equity_curve: "pd.Series", path) -> None:
    peak = equity_curve.cummax()
    drawdown_pct = (equity_curve - peak) / peak * 100
    _save_chart(drawdown_pct, path, "Drawdown (%)", "Drawdown (%)")
