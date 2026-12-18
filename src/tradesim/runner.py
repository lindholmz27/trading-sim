"""Orchestrate local simulations and vault reports."""

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .analytics.flags import compute_flags
from .analytics.metrics import compute_metrics
from .brokers.sim_broker import SimBroker
from .config import load_settings
from .data.csv_source import CSVDataSource
from .engine.engine import BacktestEngine
from .engine.fill_model import FillModel
from .engine.portfolio import Portfolio
from .engine.run_logger import RunLogger
from .risk.manager import RiskManager
from .vault.loader import load_strategy
from .vault.parser import parse_strategy_note, validate_strategy_note
from .vault.results import write_result_note
from .vault.writer import sync_home, update_strategy_status

BENCHMARK_ID = "buy-and-hold-benchmark"

# Strategy code lives in the installed tradesim package itself, not under whatever
# repo_root a caller passes (tests point repo_root at a tmp_path fake repo that only
# contains vault/config/data fixtures, never a copy of src/tradesim). Resolve it from
# this module's own location so strategy-code loading works regardless of repo_root.
PACKAGE_ROOT = Path(__file__).resolve().parent


def _find_strategy_note(strategy_id: str, strategies_dir: Path):
    for path in strategies_dir.glob("*.md"):
        note = parse_strategy_note(path)
        if note.id == strategy_id:
            return note
    raise ValueError(f"No strategy note found with id '{strategy_id}' under {strategies_dir}")


def _run_one(strategy_id: str, start, end, repo_root: Path, *, symbol_override=None):
    """Run the engine without writing any vault output."""
    settings = load_settings(repo_root / "config" / "settings.yaml")
    note = _find_strategy_note(strategy_id, repo_root / "vault" / "Strategies")
    package_root = PACKAGE_ROOT
    errors = validate_strategy_note(note, package_root)
    if errors:
        raise ValueError(f"Strategy note '{strategy_id}' failed validation: " + "; ".join(errors))

    if symbol_override is not None:
        note.frontmatter["params"] = {**note.params, "symbol": symbol_override}
    strategy = load_strategy(note, package_root)
    source = CSVDataSource(repo_root / settings["paths"]["cache_dir"])
    bars = source.get_bars(note.params["symbol"], strategy.timeframe, start, end)
    portfolio = Portfolio(settings["account"]["starting_equity"])
    logger = RunLogger()
    fill_model = FillModel(settings["fill_model"], settings["costs"])
    broker = SimBroker(portfolio, fill_model, logger)
    risk_manager = RiskManager(settings["risk"], logger)
    engine = BacktestEngine(strategy, bars, broker, risk_manager, portfolio, logger, settings)
    return note, strategy, engine.run(), bars, settings, logger


def _benchmark_summary(symbol, start, end, oos_start, repo_root):
    try:
        _, _, result, _, _, _ = _run_one(
            BENCHMARK_ID, start, end, repo_root, symbol_override=symbol
        )
        metrics = compute_metrics(result.closed_trades, result.equity_curve, oos_start)
        return {
            f"benchmark_net_pnl_{period}": round(sample["net_pnl"], 2)
            for period, sample in metrics.items() if sample
        }
    except Exception:
        # A missing or failed benchmark must never block the primary result.
        return {}


def run_backtest(
    strategy_id: str, start, end, oos_start=None, *, repo_root: Path = Path.cwd()
) -> dict:
    repo_root = Path(repo_root)
    note, strategy, result, _, settings, logger = _run_one(strategy_id, start, end, repo_root)
    metrics = compute_metrics(result.closed_trades, result.equity_curve, oos_start)
    flags = compute_flags(metrics)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results_dir = repo_root / "vault" / "Results"
    run_log_dir = results_dir / f"{strategy_id}__{run_id}"
    run_log_dir.mkdir(parents=True, exist_ok=True)
    logger.write_jsonl(run_log_dir / "run_log.jsonl")

    symbol = note.params["symbol"]
    costs = settings["costs"]
    fill = settings["fill_model"]
    settings_summary = {
        "data": f"{symbol} {strategy.timeframe} {start} to {end}",
        "costs": (
            f"commission_per_share={costs['commission_per_share']}, "
            f"commission_per_trade={costs['commission_per_trade']}, "
            f"regulatory_fee_per_share={costs['regulatory_fee_per_share']}, "
            f"half_spread_bps={fill['market_order_half_spread_bps']}, "
            f"slippage_bps={fill['market_order_slippage_bps']}"
        ),
        "risk": ", ".join(f"{k}={v}" for k, v in settings["risk"].items()),
    }
    if strategy_id != BENCHMARK_ID:
        settings_summary.update(_benchmark_summary(symbol, start, end, oos_start, repo_root))

    result_path = write_result_note(
        note, run_id, mode="backtest",
        period_in_sample=f"{start} to {oos_start if oos_start is not None else end}",
        period_out_of_sample=f"{oos_start} to {end}" if oos_start is not None else None,
        metrics=metrics, equity_curve=result.equity_curve, flags=flags,
        settings_summary=settings_summary, results_dir=results_dir,
    )

    last_tested = datetime.now(timezone.utc).isoformat()
    net_pnl = round(metrics["in_sample"]["net_pnl"], 2)
    trades = metrics["in_sample"]["trades"]
    update_strategy_status(
        note, status="backtesting", last_tested=last_tested,
        test_history_line=(
            f"- {last_tested}: backtest run {run_id}, net_pnl={net_pnl}, "
            f"trades={trades}, flags={flags}"
        ),
    )
    strategies_dir = repo_root / "vault" / "Strategies"
    notes = [parse_strategy_note(p) for p in sorted(strategies_dir.glob("*.md"))]
    sync_home(repo_root / "vault" / "Home.md", notes)
    return {
        "run_id": run_id,
        "net_pnl": net_pnl,
        "trades": trades,
        "flags": flags,
        "result_note_path": str(result_path),
    }


def vault_sync(*, repo_root: Path = Path.cwd()) -> dict:
    repo_root = Path(repo_root)
    strategies_dir = repo_root / "vault" / "Strategies"
    errors_by_note = {}
    notes = []
    for path in sorted(strategies_dir.glob("*.md")):
        note = parse_strategy_note(path)
        notes.append(note)
        errors = validate_strategy_note(note, PACKAGE_ROOT)
        if errors:
            errors_by_note[str(path)] = errors
    sync_home(repo_root / "vault" / "Home.md", notes)
    return {"validation_errors": errors_by_note}


def data_fetch_report(symbols: list, timeframe: str, *, repo_root: Path = Path.cwd()) -> dict:
    repo_root = Path(repo_root)
    settings = load_settings(repo_root / "config" / "settings.yaml")
    cache_dir = repo_root / settings["paths"]["cache_dir"]
    report = {}
    for symbol in symbols:
        path = cache_dir / f"{symbol}_{timeframe}.csv"
        if not path.exists():
            report[symbol] = {"cached": False}
            continue
        timestamps = pd.read_csv(path, usecols=["timestamp"])["timestamp"]
        report[symbol] = {
            "cached": True,
            "bar_count": len(timestamps),
            "start": str(timestamps.min()),
            "end": str(timestamps.max()),
        }
    return report


def report_run(run_id: str, *, repo_root: Path = Path.cwd()) -> str:
    results_dir = Path(repo_root) / "vault" / "Results"
    path = next(results_dir.glob(f"*__{run_id}.md"), None)
    if path is None:
        raise ValueError(f"No result note found for run id '{run_id}'")

    lines = path.read_text(encoding="utf-8").splitlines()
    first = lines.index("---")
    second = lines.index("---", first + 1)
    frontmatter = "\n".join(lines[first:second + 1])
    try:
        start = lines.index("## Headline metrics", second + 1)
    except ValueError:
        return frontmatter
    end = start + 1
    while end < len(lines) and not lines[end].startswith("## "):
        end += 1
    return frontmatter + "\n\n" + "\n".join(lines[start:end])
