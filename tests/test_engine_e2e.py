"""Exercise the runner against an isolated copy of the example vault and SPY data."""

import shutil
from pathlib import Path

import pytest

from tradesim.runner import data_fetch_report, report_run, run_backtest, vault_sync

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def example_repo(tmp_path):
    for relative_path in (
        "vault/Strategies/Example - MA Crossover.md",
        "vault/Strategies/Example - Buy and Hold Benchmark.md",
        "vault/Templates/Result.md",
        "vault/Home.md",
        "config/settings.yaml",
    ):
        destination = tmp_path / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO_ROOT / relative_path, destination)

    cache = tmp_path / "data" / "cache"
    cache.mkdir(parents=True)
    shutil.copy(REPO_ROOT / "tests" / "fixtures" / "SPY_1d.csv", cache)


def _metric_labels(text):
    lines = text.splitlines()
    start = lines.index("## Headline metrics") + 1
    labels = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        if line.startswith("| "):
            labels.append(line.split("|")[1].strip())
    return labels


def _assert_result(tmp_path, summary, strategy_id, note_stem):
    run_id = summary["run_id"]
    assert isinstance(run_id, str) and run_id
    assert isinstance(summary["flags"], list)

    note = Path(summary["result_note_path"])
    assert note.is_file()
    content = note.read_text(encoding="utf-8")
    assert f"# Result: [[{note_stem}]]" in content
    assert run_id in content

    template = tmp_path / "vault" / "Templates" / "Result.md"
    expected = _metric_labels(template.read_text(encoding="utf-8"))
    assert expected
    assert _metric_labels(content) == expected

    chart_dir = tmp_path / "vault" / "Results" / f"{strategy_id}__{run_id}"
    for filename in ("equity_curve.png", "drawdown.png"):
        chart = chart_dir / filename
        assert chart.is_file()
        assert chart.stat().st_size > 0


def test_backtest_ma_crossover_example_e2e(tmp_path):
    summary = run_backtest(
        "ma-crossover-example", "2022-01-01", "2023-12-31", "2023-06-01", repo_root=tmp_path
    )
    _assert_result(tmp_path, summary, "ma-crossover-example", "Example - MA Crossover")


def test_backtest_buy_and_hold_benchmark_e2e(tmp_path):
    summary = run_backtest(
        "buy-and-hold-benchmark", "2022-01-01", "2023-12-31", "2023-06-01", repo_root=tmp_path
    )
    _assert_result(tmp_path, summary, "buy-and-hold-benchmark", "Example - Buy and Hold Benchmark")


def test_backtests_produce_meaningfully_different_metrics(tmp_path):
    summary_ma = run_backtest(
        "ma-crossover-example", "2022-01-01", "2023-12-31", "2023-06-01", repo_root=tmp_path
    )
    summary_bh = run_backtest(
        "buy-and-hold-benchmark", "2022-01-01", "2023-12-31", "2023-06-01", repo_root=tmp_path
    )
    assert Path(summary_ma["result_note_path"]).is_file()
    assert Path(summary_bh["result_note_path"]).is_file()
    assert (
        summary_ma["trades"] != summary_bh["trades"]
        or abs(summary_ma["net_pnl"] - summary_bh["net_pnl"]) > 0.01
    )


def test_vault_sync_e2e(tmp_path):
    result = vault_sync(repo_root=tmp_path)
    assert result["validation_errors"] == {}

    home = (tmp_path / "vault" / "Home.md").read_text(encoding="utf-8")
    start = "<!-- AUTO-GENERATED: tradesim vault sync -- do not edit between these markers -->"
    before, opening, remainder = home.partition(start)
    generated, closing, after = remainder.partition("<!-- END AUTO-GENERATED -->")
    assert opening and closing
    assert "ma-crossover-example" in generated
    assert "buy-and-hold-benchmark" in generated
    assert "## Start here" in before + after
    assert "### idea: intraday" in before + after


def test_data_fetch_report_e2e(tmp_path):
    report = data_fetch_report(["SPY"], "1d", repo_root=tmp_path)
    assert report["SPY"]["cached"] is True
    assert report["SPY"]["bar_count"] > 0

    report = data_fetch_report(["NOPE"], "1d", repo_root=tmp_path)
    assert report["NOPE"]["cached"] is False


def test_report_run_e2e(tmp_path):
    summary = run_backtest(
        "buy-and-hold-benchmark", "2022-01-01", "2023-12-31", None, repo_root=tmp_path
    )
    text = report_run(summary["run_id"], repo_root=tmp_path)
    assert "run_id" in text
    assert "Headline metrics" in text
