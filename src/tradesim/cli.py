"""Command-line interface for tradesim."""

import argparse


def _placeholder(args: argparse.Namespace) -> int:
    print(f"{args.path}: not implemented yet")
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
    fetch.set_defaults(handler=_placeholder, path="data fetch")

    for name in ("backtest", "walkforward"):
        run = commands.add_parser(name)
        run.add_argument("--strategy", required=True)
        run.add_argument("--start", required=True)
        run.add_argument("--end", required=True)
        run.add_argument("--oos-start")
        run.set_defaults(handler=_placeholder, path=name)

    paper = commands.add_parser("paper").add_subparsers(required=True)
    start = paper.add_parser("start")
    start.add_argument("--strategy", required=True)
    start.set_defaults(handler=_placeholder, path="paper start")
    paper.add_parser("status").set_defaults(handler=_placeholder, path="paper status")

    commands.add_parser("kill").set_defaults(handler=_placeholder, path="kill")

    vault = commands.add_parser("vault").add_subparsers(required=True)
    vault.add_parser("sync").set_defaults(handler=_placeholder, path="vault sync")

    report = commands.add_parser("report")
    report.add_argument("--run", required=True)
    report.set_defaults(handler=_placeholder, path="report")

    args = parser.parse_args(argv)
    return args.handler(args)


if __name__ == '__main__':
    raise SystemExit(main())
