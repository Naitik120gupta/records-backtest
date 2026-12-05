# Receipt extraction backtest

50 receipts from CORD-v2 (test split, CC BY 4.0). Fields: total, subtotal, tax. A field is correct when the amount matches after removing separators; when the receipt does not print a field, the correct answer is null. *Degraded* = the same OCR text with digit/letter confusions (0→O, 1→l, 5→S, 8→B), merged tokens and ~3% of lines lost.

## Clean OCR

| Extractor | All 3 fields right | total | subtotal | tax | invented | p50 / p95 latency | tokens/receipt |
|---|---|---|---|---|---|---|---|
| rules | **31/50 (62%)** | 40/50 | 43/50 | 47/50 | 0 | 0.04 / 0.11 ms | 0 |
| openai/gpt-oss-20b | **42/50 (84%)** | 48/50 | 47/50 | 47/50 | 5 | 0.8 / 1.0 s | 437 |
| qwen/qwen3.8-27b | **45/50 (90%)** | 48/50 | 47/50 | 50/50 | 5 | 0.4 / 0.6 s | 214 |
| openai/gpt-oss-20b + repair | **42/50 (84%)** | 48/50 | 47/50 | 47/50 | 5 | same model call | — |
| qwen/qwen3.8-27b + repair | **45/50 (90%)** | 48/50 | 47/50 | 50/50 | 5 | same model call | — |

## Degraded OCR

| Extractor | All 3 fields right | total | subtotal | tax | invented | p50 / p95 latency | tokens/receipt |
|---|---|---|---|---|---|---|---|
| rules | **18/50 (36%)** | 31/50 | 39/50 | 44/50 | 0 | 0.03 / 0.09 ms | 0 |
| openai/gpt-oss-20b | **30/50 (60%)** | 41/50 | 42/50 | 45/50 | 6 | 0.9 / 1.3 s | 477 |
| qwen/qwen3.8-27b | **36/50 (72%)** | 43/50 | 43/50 | 50/50 | 5 | 0.4 / 0.8 s | 210 |
| openai/gpt-oss-20b + repair | **37/50 (74%)** | 46/50 | 45/50 | 45/50 | 6 | same model call | — |
| qwen/qwen3.8-27b + repair | **44/50 (88%)** | 48/50 | 46/50 | 50/50 | 5 | same model call | — |

Latency is wall-clock per API call from Ghaziabad, including network; cached calls are excluded. Cost = tokens/receipt × the provider's per-token price. *+ repair* = the same model output with look-alike letters inside amounts turned back into digits (O→0, l→1, S→5, B→8); no extra model call.

See [failures.md](failures.md) for every miss.
