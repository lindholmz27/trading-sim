from dataclasses import dataclass, field


@dataclass
class Signal:
    """A strategy's trading intent.

    size_hint is the target fraction of equity (0, 1]. With None, the risk
    manager decides, falling back to max_position_size_pct. When set,
    stop_price drives max_risk_per_trade_pct sizing in the risk manager.
    """

    symbol: str
    side: str  # "buy" | "sell" | "flat"
    size_hint: float | None = None
    stop_price: float | None = None
    reason: str = ""
    tag: str | None = None
