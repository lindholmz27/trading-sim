---
type: concept
tags: [indicator, oscillator]
---

# RSI (Relative Strength Index)

## In one sentence
An oscillator from 0 to 100 measuring how strong recent up-moves were relative to down-moves.

## Details
- RSI = 100 − 100 ÷ (1 + RS), where RS = average gain ÷ average loss over N periods (Wilder smoothing).
- Developed by J. Welles Wilder (1978) with N = 14. Traditional reading: above 70 "overbought," below 30 "oversold."
- Larry Connors popularized **N = 2**: very short, reacting to just the last couple of days. Readings below 5–10 flag sharp short-term pullbacks.

## Used in
- [[RSI2 Mean Reversion]]

## Implementation notes
- Different libraries smooth differently (Wilder vs simple vs exponential). With N = 2 these differences change signals noticeably. Pick one, document it, and keep it fixed.

## Related
- [[Moving Averages]]
