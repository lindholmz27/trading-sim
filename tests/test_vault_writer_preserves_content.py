import shutil
from pathlib import Path

import pytest

from tradesim.vault import parse_strategy_note, sync_home, update_strategy_status, write_result_note

VAULT = Path(__file__).resolve().parents[1] / "vault"
START = b"<!-- AUTO-GENERATED: tradesim vault sync -- do not edit between these markers -->"
END = b"<!-- END AUTO-GENERATED -->"
ENTRY = "- 2024-06-01: backtest run xyz, net_pnl=123.45"


@pytest.fixture
def copies(tmp_path):
    home = shutil.copy(VAULT / "Home.md", tmp_path)
    notes = []
    for name in ("Example - MA Crossover.md", "Example - Buy and Hold Benchmark.md"):
        copy = shutil.copy(VAULT / "Strategies" / name, tmp_path)
        notes.append(parse_strategy_note(Path(copy)))
    return Path(home), notes


def test_status_and_history(copies):
    _, notes = copies
    note = notes[0]
    original = note.path.read_bytes()
    update_strategy_status(note, "backtesting", "2024-06-01T00:00:00Z", ENTRY)
    expected = original.replace(b"status: idea\n", b"status: backtesting\n", 1)
    expected = expected.replace(b"last_tested: null\n", b"last_tested: 2024-06-01T00:00:00Z\n", 1)
    assert note.path.read_bytes() == expected + ENTRY.encode() + b"\n"
    assert ENTRY in parse_strategy_note(note.path).body.split("## Test history\n")[1]


def test_append_before_next_heading(copies):
    _, notes = copies
    note = notes[1]
    prefix = note.path.read_bytes() + b"- prior run\n\n"
    suffix = b"## Notes\nstatus: untouched\n"
    note.path.write_bytes((prefix + suffix).replace(b"\n", b"\r\n"))
    update_strategy_status(note, "idea", "null", ENTRY)
    expected = prefix + ENTRY.encode() + b"\n" + suffix
    assert note.path.read_bytes() == expected.replace(b"\n", b"\r\n")


def test_home_sync_and_replace(copies):
    home, notes = copies
    original = home.read_bytes()
    title = b"# Trading Brain: Home\n"
    before, after = original.split(title)
    for heading in (b"## Start here", b"### idea: intraday", b"### idea: swing"):
        assert heading in after

    for status, ordered in (("idea", notes[::-1]), ("backtesting", notes)):
        notes[0].frontmatter["status"] = status
        sync_home(home, notes)
        table = [
            "## Status (auto-generated)",
            "| id | name | status | last_tested |",
            "|---|---|---|---|",
            *(f"| {n.id} | {n.name} | {n.status} | {n.last_tested} |" for n in ordered),
        ]
        block = START + b"\n" + "\n".join(table).encode() + b"\n" + END
        assert home.read_bytes() == before + title + b"\n" + block + b"\n" + after


@pytest.mark.parametrize("split", [None, "2024-01-03"])
def test_result_note_and_charts(copies, tmp_path, split):
    import pandas as pd

    from tradesim.analytics.metrics import compute_metrics

    _, notes = copies
    curve = pd.Series([100, 90, 110, 105], index=pd.date_range("2024-01-01", periods=4))
    metrics = compute_metrics([], curve, split)
    path = write_result_note(
        notes[0], "xyz", "backtest", "2024-01-01", split, metrics, curve,
        ["insufficient-sample"], {"benchmark_net_pnl_in_sample": 5}, tmp_path / "Results",
    )
    assert path == tmp_path / "Results/ma-crossover-example__xyz.md"
    text = path.read_text(encoding="utf-8")
    assert "# Result: [[Example - MA Crossover]] — xyz" in text
    assert "flags: [insufficient-sample]" in text
    assert "| Benchmark (buy & hold) | 5 |  |" in text
    assert ("| Trades | 0 | 0 |" if split else "| Trades | 0 |  |") in text

    def row_labels(markdown):
        return [line.split("|")[1] for line in markdown.splitlines() if line.startswith("|")]

    template = (VAULT / "Templates/Result.md").read_text(encoding="utf-8")
    assert row_labels(text) == row_labels(template)
    for name in ("equity_curve.png", "drawdown.png"):
        assert f"![[{name}]]" in text
        assert (path.with_suffix("") / name).read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
