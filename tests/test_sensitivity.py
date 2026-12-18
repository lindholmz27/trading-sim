from pathlib import Path

from tradesim.runner import run_sensitivity


def test_sensitivity_variants_produce_different_results(tmp_path):
    result = run_sensitivity(
        "ma-crossover-example", "2022-01-01", "2023-12-31", repo_root=tmp_path
    )
    for parameter in ("fast", "slow"):
        pnls = {v["net_pnl_in_sample"] for v in result["parameters"][parameter]}
        assert len(pnls) > 1, parameter
    assert Path(result["report_json_path"]).is_file()
    assert Path(result["report_md_path"]).is_file()
