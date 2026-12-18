# The project spec leaves the exact numerical thresholds to judgment.
def compute_flags(metrics: dict) -> list[str]:
    primary = metrics["in_sample"]
    oos = metrics.get("out_of_sample")
    flags = []
    if primary["trades"] + (oos["trades"] if oos else 0) < 100:
        flags.append("insufficient-sample")
    if oos is not None and primary["return_pct"] > 0:
        if oos["return_pct"] < 0.5 * primary["return_pct"]:
            flags.append("likely-overfit")

    # Evaluate tail risk on the primary sample and costs across the full run.
    if (
        primary["win_rate"] > 0.5
        and primary["avg_win"] > 0
        and abs(primary["largest_loss"]) > 3 * primary["avg_win"]
    ):
        flags.append("tail-risk")
    gross = primary["gross_pnl"] + (oos["gross_pnl"] if oos else 0)
    net = primary["net_pnl"] + (oos["net_pnl"] if oos else 0)
    if gross > 0 and net <= 0:
        flags.append("edge-eaten-by-costs")
    return flags
