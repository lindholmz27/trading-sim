---
id: pead
name: Post-Earnings Announcement Drift (PEAD)
status: idea
style: swing
markets: [US-equities]
timeframe: 1d
evidence: contested
code: null
params:
  surprise_measure: earnings_announcement_return
  hold_days: 20
  bucket: top_decile_surprise
tags: [event-driven, earnings, swing, academic, possibly-dead]
sources:
  - "Bernard & Thomas (1989), Post-Earnings-Announcement Drift"
  - "Martineau (2022), Rest in Peace Post-Earnings Announcement Drift, Critical Finance Review 11(3-4)"
last_tested: null
---

# Post-Earnings Announcement Drift

## Idea in plain English
After a big positive earnings surprise, the stock keeps drifting up for weeks; after a negative one, it keeps drifting down. Buy big positive surprises after the announcement and hold for a few weeks.

## Why it might work (the mechanism)
Investors under-react to earnings news and absorb it slowly.

## Exact entry rules
- Day after announcement: measure surprise (announcement-day abnormal return, or actual vs. expected EPS).
- Buy top-decile surprises.

## Exact exit rules
- Hold ~20–60 trading days.

## Position sizing
Equal-weight across signals in a given period.

## When it should work / when it should fail
- Historically strongest in small, illiquid stocks.

## Known weaknesses
- **May no longer exist for most stocks.** Martineau (2022): in modern markets prices fully reflect surprises on the announcement day. For large stocks, the drift has been absent since about 2006, and it disappeared more recently for microcaps.
- Needs an earnings calendar and surprise data (extra data cost).

## Evidence summary
- Decades of evidence pre-2006.
- 2022: declared dead for large caps.
- 2025: two papers argued it is still alive; a UCLA working paper tries to reconcile the conflict. **Status: contested.**
- Kept in the vault mainly as a lesson in [[Anomaly Decay After Publication]], and to test honestly if earnings data becomes available.

## Open questions to test
- Post-2010 large-cap test: does the engine confirm "no drift"? Good sanity check.

## Sources
- Martineau (2022): https://econpapers.repec.org/RePEc:now:jnlcfr:104.00000122
- UCLA Anderson Review, "Is PEAD a thing? Again?": https://anderson-review.ucla.edu/is-post-earnings-announcement-drift-a-thing-again

## Test history
<!-- Auto-updated by the engine. Append-only. Do not edit by hand. -->
