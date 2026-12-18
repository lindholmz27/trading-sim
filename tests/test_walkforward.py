from pathlib import Path

from tradesim.runner import run_walkforward


def test_walkforward_runs_multiple_windows_and_writes_note(tmp_path):
    result = run_walkforward(
        "ma-crossover-example", "2022-01-01", "2023-12-31", repo_root=tmp_path, num_windows=4
    )
    assert len(result["windows"]) == 4
    for window in result["windows"]:
        assert "net_pnl" in window
        assert "trades" in window

    note_path = Path(result["result_note_path"])
    assert note_path.is_file()
    _, frontmatter, _ = note_path.read_text(encoding="utf-8").split("---", 2)
    assert "mode: walkforward" in frontmatter.splitlines()
