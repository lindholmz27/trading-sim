from pathlib import Path

from tradesim.runner import run_cost_stress


def test_doubled_costs_do_not_improve_pnl(tmp_path):
    result = run_cost_stress(
        "ma-crossover-example", "2022-01-01", "2023-12-31", repo_root=tmp_path
    )
    assert result["doubled"]["net_pnl_in_sample"] <= result["normal"]["net_pnl_in_sample"]
    assert Path(result["report_json_path"]).is_file()
    assert Path(result["report_md_path"]).is_file()
