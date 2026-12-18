"""Orchestrate local simulations and vault reports."""

import copy
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .analytics.flags import compute_flags
from .analytics.metrics import compute_metrics
from .brokers.sim_broker import SimBroker
from .config import load_settings
from .data.alpaca_source import AlpacaDataSource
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


def _run_one(strategy_id: str, start, end, repo_root: Path, *, symbol_override=None, params_override=None, settings_override=None):
    """Run the engine without writing any vault output."""
    settings = (
        settings_override if settings_override is not None
        else load_settings(repo_root / "config" / "settings.yaml")
    )
    note = _find_strategy_note(strategy_id, repo_root / "vault" / "Strategies")
    package_root = PACKAGE_ROOT
    errors = validate_strategy_note(note, package_root)
    if errors:
        raise ValueError(f"Strategy note '{strategy_id}' failed validation: " + "; ".join(errors))

    overrides = dict(note.params)
    if symbol_override is not None:
        overrides["symbol"] = symbol_override
    if params_override:
        overrides.update(params_override)
    if overrides != note.params:
        note.frontmatter["params"] = overrides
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


def fetch_data(symbols: list, timeframe: str, start, end, *, repo_root: Path = Path.cwd()) -> dict:
    repo_root = Path(repo_root)
    settings = load_settings(repo_root / "config" / "settings.yaml")
    cache_dir = repo_root / settings["paths"]["cache_dir"]
    source = AlpacaDataSource(cache_dir)
    for symbol in symbols:
        source.get_bars(symbol, timeframe, start, end)
    return data_fetch_report(symbols, timeframe, repo_root=repo_root)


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


def _make_windows(start, end, num_windows: int) -> list:
    """Split [start, end] into num_windows non-overlapping (start, end) ISO-date-string
    windows. Every window but the last ends one day before the next window's start."""
    boundaries = pd.date_range(start, end, periods=num_windows + 1)
    windows = []
    for i in range(num_windows):
        w_start = boundaries[i]
        if i == num_windows - 1:
            w_end = boundaries[i + 1]
        else:
            w_end = boundaries[i + 1] - pd.Timedelta(days=1)
        windows.append((w_start.date().isoformat(), w_end.date().isoformat()))
    return windows


def run_walkforward(
    strategy_id: str, start, end, oos_start=None, *, num_windows: int = 5,
    repo_root: Path = Path.cwd(),
) -> dict:
    repo_root = Path(repo_root)
    windows_spec = _make_windows(start, end, num_windows)

    window_results = []
    all_trades = []
    curve_pieces = []
    cumulative_pnl = 0.0
    note = None
    for i, (w_start, w_end) in enumerate(windows_spec):
        note, strategy, result, _, settings, logger = _run_one(strategy_id, w_start, w_end, repo_root)
        metrics = compute_metrics(result.closed_trades, result.equity_curve, None)
        flags = compute_flags(metrics)
        net_pnl = round(metrics["in_sample"]["net_pnl"], 2)
        window_results.append({
            "window": i,
            "start": w_start,
            "end": w_end,
            "trades": metrics["in_sample"]["trades"],
            "net_pnl": net_pnl,
            "flags": flags,
        })
        all_trades.extend(result.closed_trades)
        shifted_curve = result.equity_curve + cumulative_pnl
        curve_pieces.append(shifted_curve)
        cumulative_pnl += net_pnl

    combined_curve = pd.concat(curve_pieces)
    agg_metrics = compute_metrics(all_trades, combined_curve, None)
    agg_flags = compute_flags(agg_metrics)

    net_pnls = [w["net_pnl"] for w in window_results]
    mean_pnl = statistics.mean(net_pnls) if net_pnls else 0.0
    stdev_pnl = statistics.pstdev(net_pnls) if net_pnls else 0.0
    coefficient_of_variation = (stdev_pnl / abs(mean_pnl)) if mean_pnl else None
    profitable_windows = sum(1 for w in window_results if w["net_pnl"] > 0)
    stability = {
        "mean_net_pnl": round(mean_pnl, 2),
        "stdev_net_pnl": round(stdev_pnl, 2),
        "coefficient_of_variation": (
            round(coefficient_of_variation, 4) if coefficient_of_variation is not None else None
        ),
        "profitable_windows": profitable_windows,
        "num_windows": num_windows,
    }

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    results_dir = repo_root / "vault" / "Results"
    settings_summary = {
        "data": f"{note.params['symbol']} {strategy_id} {start} to {end}, {num_windows} windows",
        "costs": "see per-window settings (unchanged across windows)",
        "risk": "see config/settings.yaml",
    }
    result_path = write_result_note(
        note, run_id, mode="walkforward",
        period_in_sample=f"{start} to {end}",
        period_out_of_sample=None,
        metrics=agg_metrics, equity_curve=combined_curve, flags=agg_flags,
        settings_summary=settings_summary, results_dir=results_dir,
    )

    extra_lines = [
        "",
        "## Walk-forward windows",
        "| Window | Start | End | Trades | Net P&L | Flags |",
        "|---|---|---|---|---|---|",
    ]
    for w in window_results:
        extra_lines.append(
            f"| {w['window']} | {w['start']} | {w['end']} | {w['trades']} | "
            f"{w['net_pnl']} | {', '.join(w['flags'])} |"
        )
    extra_lines += [
        "",
        "## Stability summary",
        f"- Mean net P&L per window: {stability['mean_net_pnl']}",
        f"- Std dev: {stability['stdev_net_pnl']}",
        f"- Coefficient of variation: {stability['coefficient_of_variation']}",
        f"- Profitable windows: {profitable_windows} / {num_windows}",
        "",
    ]
    with open(result_path, "a", encoding="utf-8") as f:
        f.write("\n".join(extra_lines))

    print("Walk-forward windows:")
    for w in window_results:
        print(f"  window {w['window']}: {w['start']}..{w['end']} trades={w['trades']} net_pnl={w['net_pnl']} flags={w['flags']}")
    print("Stability summary:", stability)
    print("Result note:", result_path)

    return {
        "run_id": run_id,
        "windows": window_results,
        "stability": stability,
        "result_note_path": str(result_path),
    }


def run_sensitivity(strategy_id: str, start, end, oos_start=None, *, repo_root: Path = Path.cwd()) -> dict:
    repo_root = Path(repo_root)
    note, strategy, result, _, settings, logger = _run_one(strategy_id, start, end, repo_root)
    base_metrics = compute_metrics(result.closed_trades, result.equity_curve, oos_start)
    base_net_pnl = base_metrics["in_sample"]["net_pnl"]
    base_net_pnl_oos = base_metrics["out_of_sample"]["net_pnl"] if base_metrics.get("out_of_sample") else None

    parameters = {}
    any_narrow = False
    for name, value in note.params.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            continue
        variants = []
        for pct in (-50, -20, 20, 50):
            if isinstance(value, int):
                variant_value = max(1, round(value * (1 + pct / 100)))
            else:
                variant_value = value * (1 + pct / 100)
            _, _, v_result, _, _, _ = _run_one(
                strategy_id, start, end, repo_root, params_override={name: variant_value}
            )
            v_metrics = compute_metrics(v_result.closed_trades, v_result.equity_curve, oos_start)
            v_net_pnl = v_metrics["in_sample"]["net_pnl"]
            v_net_pnl_oos = v_metrics["out_of_sample"]["net_pnl"] if v_metrics.get("out_of_sample") else None

            if base_net_pnl > 0:
                within_band = (v_net_pnl > 0) and abs(v_net_pnl - base_net_pnl) <= 0.5 * abs(base_net_pnl)
            else:
                within_band = True
            if not within_band:
                any_narrow = True

            variants.append({
                "variant_pct": pct,
                "value": variant_value,
                "net_pnl_in_sample": round(v_net_pnl, 2),
                "net_pnl_out_of_sample": round(v_net_pnl_oos, 2) if v_net_pnl_oos is not None else None,
                "trades_in_sample": v_metrics["in_sample"]["trades"],
                "profitable": v_net_pnl > 0,
                "within_band": within_band,
            })
        parameters[name] = variants

    report_flags = ["narrow-sensitivity"] if any_narrow else []
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = {
        "strategy": strategy_id,
        "run_id": run_id,
        "period": {"start": str(start), "end": str(end), "oos_start": str(oos_start) if oos_start else None},
        "base_case": {
            "params": note.params,
            "net_pnl_in_sample": round(base_net_pnl, 2),
            "net_pnl_out_of_sample": round(base_net_pnl_oos, 2) if base_net_pnl_oos is not None else None,
        },
        "parameters": parameters,
        "flags": report_flags,
    }

    run_dir = repo_root / "vault" / "Results" / f"{strategy_id}__{run_id}"
    run_dir.mkdir(parents=True, exist_ok=True)
    json_path = run_dir / "sensitivity_report.json"
    md_path = run_dir / "sensitivity_report.md"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    md_lines = [
        f"# Sensitivity report: {strategy_id} ({run_id})",
        "",
        f"Base case params: {note.params}",
        f"Base case net P&L (in-sample): {report['base_case']['net_pnl_in_sample']}",
        f"Flags: {', '.join(report_flags) if report_flags else 'none'}",
        "",
        "Band rule: a variant is 'within band' if the base case was profitable and the "
        "variant stays profitable while keeping at least half the base case's net P&L "
        "(if the base case wasn't profitable, nothing can collapse further, so every "
        "variant counts as within band).",
        "",
    ]
    for name, variants in parameters.items():
        md_lines.append(f"## Parameter: {name}")
        md_lines.append("| Variant % | Value | Net P&L (in-sample) | Net P&L (OOS) | Trades | Profitable | Within band |")
        md_lines.append("|---|---|---|---|---|---|---|")
        for v in variants:
            md_lines.append(
                f"| {v['variant_pct']} | {v['value']} | {v['net_pnl_in_sample']} | "
                f"{v['net_pnl_out_of_sample']} | {v['trades_in_sample']} | {v['profitable']} | {v['within_band']} |"
            )
        md_lines.append("")
    md_path.write_text("\n".join(md_lines), encoding="utf-8")

    print(f"Sensitivity report for {strategy_id} ({run_id}):")
    print(f"  base case net P&L (in-sample): {report['base_case']['net_pnl_in_sample']}")
    for name, variants in parameters.items():
        print(f"  {name}: " + ", ".join(f"{v['variant_pct']}%={v['net_pnl_in_sample']}" for v in variants))
    print("  flags:", report_flags)
    print("  report files:", json_path, md_path)

    report["report_json_path"] = str(json_path)
    report["report_md_path"] = str(md_path)
    return report


def run_cost_stress(strategy_id: str, start, end, oos_start=None, *, repo_root: Path = Path.cwd()) -> dict:
    repo_root = Path(repo_root)
    normal_settings = load_settings(repo_root / "config" / "settings.yaml")
    doubled_settings = copy.deepcopy(normal_settings)
    doubled_settings["costs"]["commission_per_share"] *= 2
    doubled_settings["costs"]["commission_per_trade"] *= 2
    doubled_settings["costs"]["regulatory_fee_per_share"] *= 2
    doubled_settings["fill_model"]["market_order_slippage_bps"] *= 2
    doubled_settings["fill_model"]["market_order_half_spread_bps"] *= 2

    def _run(settings_override):
        _, _, result, _, _, _ = _run_one(
            strategy_id, start, end, repo_root, settings_override=settings_override
        )
        metrics = compute_metrics(result.closed_trades, result.equity_curve, oos_start)
        in_sample = metrics["in_sample"]
        out_of_sample = metrics.get("out_of_sample")
        return {
            "net_pnl_in_sample": round(in_sample["net_pnl"], 2),
            "net_pnl_out_of_sample": round(out_of_sample["net_pnl"], 2) if out_of_sample else None,
            "trades": in_sample["trades"],
            "expectancy": round(in_sample["expectancy"], 2),
        }

    normal = _run(normal_settings)
    doubled = _run(doubled_settings)
    normal_net_pnl = normal["net_pnl_in_sample"]
    doubled_net_pnl = doubled["net_pnl_in_sample"]
    edge_survives = doubled_net_pnl > 0
    pnl_retained_pct = (
        round(doubled_net_pnl / normal_net_pnl * 100, 2) if normal_net_pnl else None
    )

    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = {
        "strategy": strategy_id,
        "run_id": run_id,
        "period": {"start": str(start), "end": str(end), "oos_start": str(oos_start) if oos_start else None},
        "normal": normal,
        "doubled": doubled,
        "edge_survives": edge_survives,
        "pnl_retained_pct": pnl_retained_pct,
    }

    run_dir = repo_root / "vault" / "Results" / f"{strategy_id}__{run_id}"
    run_dir.mkdir(parents=True, exist_ok=True)
    json_path = run_dir / "cost_stress_report.json"
    md_path = run_dir / "cost_stress_report.md"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    md_lines = [
        f"# Cost stress report: {strategy_id} ({run_id})",
        "",
        "Doubled run doubles commission_per_share, commission_per_trade, "
        "regulatory_fee_per_share, market_order_slippage_bps, and "
        "market_order_half_spread_bps versus config/settings.yaml's normal values.",
        "",
        "| | Net P&L (in-sample) | Net P&L (OOS) | Trades | Expectancy |",
        "|---|---|---|---|---|",
        f"| Normal | {normal['net_pnl_in_sample']} | {normal['net_pnl_out_of_sample']} | {normal['trades']} | {normal['expectancy']} |",
        f"| Doubled | {doubled['net_pnl_in_sample']} | {doubled['net_pnl_out_of_sample']} | {doubled['trades']} | {doubled['expectancy']} |",
        "",
        f"Edge survives doubled costs: {edge_survives}",
        f"P&L retained at doubled costs: {pnl_retained_pct}%",
        "",
    ]
    md_path.write_text("\n".join(md_lines), encoding="utf-8")

    print(f"Cost stress report for {strategy_id} ({run_id}):")
    print("  normal:", normal)
    print("  doubled:", doubled)
    print("  edge_survives:", edge_survives, "pnl_retained_pct:", pnl_retained_pct)
    print("  report files:", json_path, md_path)

    report["report_json_path"] = str(json_path)
    report["report_md_path"] = str(md_path)
    return report
