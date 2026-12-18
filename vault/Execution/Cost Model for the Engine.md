---
type: execution
tags: [costs, engine, spec, defaults]
checked: 2026-12-18
---

# Cost Model for the Engine

A proposed **pessimistic default** cost model for spec section 5.3, built from the research in this folder. Every number below is a **starting assumption to be calibrated** with your own paper-trading fills, not a measured fact. All values should live in `config/settings.yaml`.

## 1. Explicit fees (from [[Fees and Regulatory Costs]])
```yaml
fees:
  commission:            # per broker profile
    alpaca:   {per_share: 0.0, min: 0.0}
    ibkr_pro_tiered: {per_share: 0.0035, min: 0.35, max_pct_of_value: 0.01}
  sec_fee:               # sells only, dated schedule
    - {effective: 2026-04-04, per_million: 20.60}
  finra_taf:             # sells only
    - {effective: 2026-01-01, per_share: 0.000195, min: 0.01, max: 9.79}
  round_up_to_cent: true
```

## 2. Spread
- If quote data is available: pay the actual half-spread at the time of the fill.
- If only bars are available, estimate half-spread as `max(half_tick, base_bps × liquidity_factor)` with time-of-day multipliers:
```yaml
spread:
  base_half_spread_bps: {liquid_etf: 0.5, large_cap: 2, mid_cap: 8, small_cap: 25}
  time_multiplier:            # assumptions, calibrate from paper fills
    "09:30-09:45": 3.0
    "09:45-10:00": 1.5
    "10:00-15:50": 1.0
    "15:50-16:00": 1.5
```

## 3. Slippage
```yaml
slippage:
  market_order_extra_bps: 1.0       # on top of spread
  stop_order: worse_of(stop_price, next_bar_open) + 2.0 bps
  gap_through_stop: fill_at_open    # never at the stop price
  limit_order: fill_only_if_traded_through_by: 1_tick
  price_improvement: 0              # never assumed
```

## 4. Market impact
```yaml
impact:
  max_participation_of_bar_volume: 0.01   # reject/resize above this
  square_root_Y: 1.0                       # impact = Y * sigma_daily * sqrt(Q / ADV)
```
See [[Spreads Slippage and Market Impact]].

## 5. Auctions (from [[Auctions and Order Timing]])
```yaml
auctions:
  moc_cutoff: "15:50"     # signal must be final before this
  moo_cutoff: "09:28"
  auction_fill: official_price, no spread
```

## 6. Halts
- If a symbol is halted (LULD), no orders fill until reopen; stops fill at the reopen price.

## 7. Stress test
- Every backtest also runs at **2× all costs** (spec section 6). If the strategy only works at 1×, it fails.

## 8. Calibration loop (paper phase)
For every paper order, log: signal time, signal price, bid/ask at submission, fill price, fill time, shares, fees. Weekly:
- Compare actual vs. modeled cost per trade, by symbol and time of day.
- Update the multipliers above. Never lower costs below what was actually observed.

## Related
- [[Transaction Costs and Slippage]]
- [[Paper Trading Realism]]
- [[Strategy Evaluation Checklist]]
