from dataclasses import dataclass
from typing import Literal

OrderSide = Literal["buy", "sell"]
OrderType = Literal["market", "limit", "stop", "stop_limit"]
# TODO: bracket orders


@dataclass
class Order:
    id: str
    symbol: str
    side: OrderSide
    type: OrderType
    qty: float
    limit_price: float | None = None
    stop_price: float | None = None
    status: str = "pending"
    created_bar_index: int = 0
    reason: str = ""


# Partial fills are explicitly not modeled this phase (full fill or no fill).
@dataclass
class Fill:
    order_id: str
    symbol: str
    side: OrderSide
    qty: float
    price: float
    commission: float
    regulatory_fee: float
    timestamp: object
