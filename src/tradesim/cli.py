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
    from .runner import data_fetch_report

    symbols = args.symbols.split(",")
    report = data_fetch_report(symbols, args.timeframe)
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

    for name in ("backtest", "walkforward"):
        run = commands.add_parser(name)
        run.add_argument("--strategy", required=True)
        run.add_argument("--start", required=True)
        run.add_argument("--end", required=True)
        run.add_argument("--oos-start")
        if name == "backtest":
            run.set_defaults(handler=_cmd_backtest, path=name)
        else:
            run.set_defaults(handler=_placeholder, path=name)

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
