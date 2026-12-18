import pytest

import tradesim.cli


def test_main_is_callable():
    assert callable(tradesim.cli.main)


def test_help():
    with pytest.raises(SystemExit) as exc:
        tradesim.cli.main(["--help"])
    assert exc.value.code == 0


def test_kill(capsys):
    assert tradesim.cli.main(["kill"]) == 0
    assert capsys.readouterr().out == "kill: not implemented yet\n"


def test_backtest_requires_arguments():
    with pytest.raises(SystemExit) as exc:
        tradesim.cli.main(["backtest"])
    assert exc.value.code != 0
