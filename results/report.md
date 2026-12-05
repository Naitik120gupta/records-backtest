# Receipt extraction backtest

50 receipts from CORD-v2 (test split, CC BY 4.0). Fields: total, subtotal, tax. A field is correct when the amount matches after removing separators; when the receipt does not print a field, the correct answer is null. *Degraded* = the same OCR text with digit/letter confusions (0→O, 1→l, 5→S, 8→B), merged tokens and ~3% of lines lost.

## Clean OCR

| Extractor | All 3 fields right | total | subtotal | tax | invented | p50 / p95 latency | tokens/receipt |
|---|---|---|---|---|---|---|---|
| rules | **32/50 (64%)** | 42/50 | 40/50 | 47/50 | 0 | 0.04 / 0.07 ms | 0 |
| openai/gpt-oss-20b | **42/50 (84%)** | 48/50 | 47/50 | 46/50 | 4 | 0.7 / 1.3 s | 425 |
| qwen/qwen3.8-27b | **47/50 (94%)** | 48/50 | 49/50 | 50/50 | 3 | 0.4 / 0.6 s | 217 |
| openai/gpt-oss-20b + repair | **42/50 (84%)** | 48/50 | 47/50 | 46/50 | 4 | same model call | — |
| qwen/qwen3.8-27b + repair | **47/50 (94%)** | 48/50 | 49/50 | 50/50 | 3 | same model call | — |

## Degraded OCR

| Extractor | All 3 fields right | total | subtotal | tax | invented | p50 / p95 latency | tokens/receipt |
|---|---|---|---|---|---|---|---|
| rules | **20/50 (40%)** | 34/50 | 36/50 | 41/50 | 0 | 0.04 / 0.07 ms | 0 |
| openai/gpt-oss-20b | **27/50 (54%)** | 43/50 | 40/50 | 42/50 | 6 | 0.8 / 1.3 s | 478 |
| qwen/qwen3.8-27b | **32/50 (64%)** | 42/50 | 42/50 | 47/50 | 3 | 0.4 / 0.5 s | 213 |
| openai/gpt-oss-20b + repair | **38/50 (76%)** | 48/50 | 46/50 | 43/50 | 6 | same model call | — |
| qwen/qwen3.8-27b + repair | **44/50 (88%)** | 48/50 | 48/50 | 48/50 | 3 | same model call | — |

Latency is wall-clock per API call from Ghaziabad, including network; cached calls are excluded. Cost = tokens/receipt × the provider's per-token price. *+ repair* = the same model output with look-alike letters inside amounts turned back into digits (O→0, l→1, S→5, B→8); no extra model call.

See [failures.md](failures.md) for every miss.
