# records-backtest

Before an AI extractor replaces a manual process, test it on past records, side by side with what the business does today. This repo does that for receipt amounts: a rules extractor (today's process) against two open-weight LLMs, on clean and degraded OCR, with every failure listed.

**[What broke →](LIMITATIONS.md)**

## Results

100 receipts from [CORD-v2](https://github.com/clovaai/cord) (test split, CC BY 4.0); fields `total`, `subtotal`, `tax`. Receipts 0–49 were used to find failures and design the fix; 50–99 were held out and not looked at. "All 3 right" counts a receipt only if every field matches, including null when the receipt does not print it.

| Receipts fully right | Clean OCR, dev | Clean OCR, held out | Degraded OCR, dev | Degraded OCR, held out |
|---|---|---|---|---|
| Rules (today's process) | 32/50 | 31/50 | 20/50 | 18/50 |
| gpt-oss-20b | 42/50 | 42/50 | 27/50 | 30/50 |
| qwen3.8-27b | **47/50** | **45/50** | 32/50 | 36/50 |
| qwen3.8-27b + amount repair | 47/50 | 45/50 | **44/50** | **44/50** |

- **qwen3.8-27b:** about 210 tokens and 0.4 s median per receipt via Groq; gpt-oss-20b uses about 2× the tokens and is slower.
- **Amount repair:** turns look-alike letters back into digits inside amounts (`28,O00` → `28,000`). It is free, and on held-out degraded text it takes qwen from 36 to 44 of 50.
- **Wrong labels:** 2 of qwen's 5 first-run "errors" on clean text were wrong labels or a scoring bug, not model errors. See [LIMITATIONS.md](LIMITATIONS.md).

Full tables with per-field accuracy, invented values and p50/p95 latency: [`results/report.md`](results/report.md), [`results_holdout/report.md`](results_holdout/report.md). Every miss: `results*/failures.md`.

## Run

```sh
python3 scripts/fetch_cord.py 100                 # receipts -> data/receipts.jsonl
export GROQ_API_KEY=...                            # or BACKTEST_ENV_FILE=path/to/.env
python3 backtest.py --range 0:50                   # dev set   -> results/
python3 backtest.py --range 50:100 --out results_holdout
```

Any OpenAI-compatible endpoint works (`LLM_BASE_URL`), including a local llama.cpp or vLLM server, so the same backtest can run on a client's premises without data leaving the building. Calls are cached in `.cache/`, so re-runs are free and reproducible. Needs Python 3.10+ and `httpx`.

## Layout

- `backtest.py`: money normalisation, the OCR degrader, the rules extractor, the LLM extractor, scoring and the report (one file, about 250 lines).
- `data/label_fixes.json`: the one corrected label, with the reason.
- `scripts/fetch_cord.py`: rebuilds each receipt's OCR text from CORD's word boxes.
