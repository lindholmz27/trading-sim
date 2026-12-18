"""Command-line interface for tradesim."""

import argparse


def _placeholder(args: argparse.Namespace) -> int:
    print(f"{args.path}: not implemented yet")
    return 0


def _cmd_backtest(args):
    from .runner import run_backtest

    result = run_backtest(args.strategy, args.start, args.end, getattr(args, "oos_start", None))
    print(
        f"run_id={result['run_id']} net_pnl={result['net_pnl']} "
        f"trades={result['trades']} flags={result['flags']}"
    )
    return 0


def _cmd_walkforward(args):
    from .runner import run_walkforward

    result = run_walkforward(
        args.strategy, args.start, args.end, getattr(args, "oos_start", None),
        num_windows=args.windows,
    )
    print(f"run_id={result['run_id']} result_note_path={result['result_note_path']}")
    return 0


def _cmd_sensitivity(args):
    from .runner import run_sensitivity

    run_sensitivity(args.strategy, args.start, args.end, getattr(args, "oos_start", None))
    return 0


def _cmd_cost_stress(args):
    from .runner import run_cost_stress

    run_cost_stress(args.strategy, args.start, args.end, getattr(args, "oos_start", None))
    return 0


def _cmd_report(args):
    from .runner import report_run

    print(report_run(args.run))
    return 0


def _cmd_vault_sync(args):
    from .runner import vault_sync

    result = vault_sync()
    if result["validation_errors"]:
        for path, errs in result["validation_errors"].items():
            print(f"{path}: {'; '.join(errs)}")
    else:
        print("vault sync: all strategy notes valid")
    return 0


def _cmd_data_fetch(args):
    from datetime import datetime, timezone

    from .runner import fetch_data

    symbols = args.symbols.split(",")
    end = args.end or datetime.now(timezone.utc).date().isoformat()
    report = fetch_data(symbols, args.timeframe, args.start, end)
    for symbol, info in report.items():
        print(f"{symbol}: {info}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="tradesim")
    commands = parser.add_subparsers(required=True)

    data = commands.add_parser("data").add_subparsers(required=True)
    fetch = data.add_parser("fetch")
    fetch.add_argument("--symbols", required=True)
    fetch.add_argument("--timeframe", required=True)
    fetch.add_argument("--start", required=True)
    fetch.add_argument("--end")
    fetch.set_defaults(handler=_cmd_data_fetch, path="data fetch")

    backtest = commands.add_parser("backtest")
    backtest.add_argument("--strategy", required=True)
    backtest.add_argument("--start", required=True)
    backtest.add_argument("--end", required=True)
    backtest.add_argument("--oos-start")
    backtest.set_defaults(handler=_cmd_backtest, path="backtest")

    walkforward = commands.add_parser("walkforward")
    walkforward.add_argument("--strategy", required=True)
    walkforward.add_argument("--start", required=True)
    walkforward.add_argument("--end", required=True)
    walkforward.add_argument("--oos-start")
    walkforward.add_argument("--windows", type=int, default=5)
    walkforward.set_defaults(handler=_cmd_walkforward, path="walkforward")

    sensitivity = commands.add_parser("sensitivity")
    sensitivity.add_argument("--strategy", required=True)
    sensitivity.add_argument("--start", required=True)
    sensitivity.add_argument("--end", required=True)
    sensitivity.add_argument("--oos-start")
    sensitivity.set_defaults(handler=_cmd_sensitivity, path="sensitivity")

    cost_stress = commands.add_parser("cost-stress")
    cost_stress.add_argument("--strategy", required=True)
    cost_stress.add_argument("--start", required=True)
    cost_stress.add_argument("--end", required=True)
    cost_stress.add_argument("--oos-start")
    cost_stress.set_defaults(handler=_cmd_cost_stress, path="cost-stress")

    paper = commands.add_parser("paper").add_subparsers(required=True)
    start = paper.add_parser("start")
    start.add_argument("--strategy", required=True)
    start.set_defaults(handler=_placeholder, path="paper start")
    paper.add_parser("status").set_defaults(handler=_placeholder, path="paper status")

    commands.add_parser("kill").set_defaults(handler=_placeholder, path="kill")

    vault = commands.add_parser("vault").add_subparsers(required=True)
    vault.add_parser("sync").set_defaults(handler=_cmd_vault_sync, path="vault sync")

    report = commands.add_parser("report")
    report.add_argument("--run", required=True)
    report.set_defaults(handler=_cmd_report, path="report")

    args = parser.parse_args(argv)
    return args.handler(args)


if __name__ == '__main__':
    raise SystemExit(main())
