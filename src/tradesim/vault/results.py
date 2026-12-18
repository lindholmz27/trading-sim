from datetime import datetime, timezone
from pathlib import Path

from .schema import StrategyNote


def _headline_metrics(sample: dict, benchmark) -> dict:
    return {
        "Net P&L after costs": f"{sample['net_pnl']:.2f}",
        "Trades": sample["trades"],
        "Win rate": f"{sample['win_rate']:.1%}",
        "Avg win / avg loss": f"{sample['avg_win']:.2f} / {sample['avg_loss']:.2f}",
        "Expectancy per trade": f"{sample['expectancy']:.2f}",
        "Profit factor": f"{sample['profit_factor']:.2f}",
        "Max drawdown": (
            f"{sample['max_drawdown_pct']:.1f}% ({sample['max_drawdown_duration_days']}d)"
        ),
        "Sharpe / Sortino": f"{sample['sharpe']:.2f} / {sample['sortino']:.2f}",
        "Benchmark (buy & hold)": benchmark,
    }


def write_result_note(
    note: StrategyNote,
    run_id: str,
    mode: str,
    period_in_sample: str,
    period_out_of_sample: str | None,
    metrics: dict,
    equity_curve,
    flags: list,
    settings_summary: dict,
    results_dir: Path,
) -> Path:
    """Use the original equity series for charts since metrics only contains summaries."""
    from tradesim.analytics.charts import save_drawdown_chart, save_equity_curve_chart

    stem = f"{note.id}__{run_id}"
    result_path = Path(results_dir) / f"{stem}.md"
    chart_dir = Path(results_dir) / stem
    chart_dir.mkdir(parents=True, exist_ok=True)

    primary = _headline_metrics(
        metrics["in_sample"], settings_summary.get("benchmark_net_pnl_in_sample", "")
    )
    secondary = {}
    if metrics.get("out_of_sample") is not None:
        secondary = _headline_metrics(
            metrics["out_of_sample"], settings_summary.get("benchmark_net_pnl_out_of_sample", "")
        )

    lines = [
        "---",
        "type: result",
        f"strategy: {note.id}",
        f"run_id: {run_id}",
        f"mode: {mode}",
        f"period_in_sample: {period_in_sample}",
        f"period_out_of_sample: {period_out_of_sample or ''}",
        f"created: {datetime.now(timezone.utc).isoformat()}",
        f"flags: [{', '.join(flags)}]",
        "---",
        "",
        f"# Result: [[{note.path.stem}]] — {run_id}",
        "",
        "## Settings",
        f"- Data: {settings_summary.get('data', '')}",
        f"- Costs assumed (commission / spread / slippage): {settings_summary.get('costs', '')}",
        f"- Risk settings: {settings_summary.get('risk', '')}",
        "",
        "## Headline metrics",
        "| Metric | In-sample | Out-of-sample |",
        "|---|---|---|",
        *(f"| {label} | {value} | {secondary.get(label, '')} |" for label, value in primary.items()),
        "",
        "## Flags",
        *(f"- {flag}" for flag in flags),
        "",
        "## Charts",
        "![[equity_curve.png]]",
        "![[drawdown.png]]",
        "",
        "## Notes",
        "",
    ]
    save_equity_curve_chart(equity_curve, chart_dir / "equity_curve.png")
    save_drawdown_chart(equity_curve, chart_dir / "drawdown.png")
    result_path.write_text("\n".join(lines), encoding="utf-8")
    return result_path
