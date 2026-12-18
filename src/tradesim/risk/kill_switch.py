from ..engine.orders import Fill


def kill_switch(portfolio, broker, logger, bar, reason: str) -> None:
    if not hasattr(bar, "__getitem__"):
        bar = {"close": bar.close, "timestamp": bar.timestamp}
    for symbol, position in list(portfolio.positions.items()):
        if position.qty == 0:
            continue
        qty = abs(position.qty)
        model = broker.fill_model
        commission, fee = model.commission_and_fees(qty, model.costs_cfg)
        fill = Fill(
            order_id=f"kill-switch-{symbol}",
            symbol=symbol,
            side="sell" if position.qty > 0 else "buy",
            qty=qty,
            price=bar["close"],
            commission=commission,
            regulatory_fee=fee,
            timestamp=bar["timestamp"],
        )
        portfolio.apply_fill(fill, bar)
    logger.record("halt", reason=reason)
